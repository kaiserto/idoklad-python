"""List a Detail requesty – přepis IdokladSdk.Requests.Core (BaseList, BaseDetail, EntityDetail, ExpandableDetail).

    page = (api.contact_client.list()
            .filter(lambda f: f.company_name.contains("company"))
            .filter(lambda f: f.date_last_change.is_greater_than(datetime.utcnow() - timedelta(minutes=10)))
            .sort(lambda s: s.id.asc())
            .page_size(100)
            .page(1)
            .get())

    detail = api.contact_client.detail(5).include(lambda e: e.bank, lambda e: e.country.currency).get()
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Callable, Dict, Iterator, Optional, Type

from ..models.base import MODELS
from . import expands as _expands
from . import filters as _filters
from . import sorts as _sorts
from .modifiers.expand import ExpandModifier
from .modifiers.filters import FilterModifier
from .modifiers.select import SelectModifier
from .modifiers.sort import SortModifier
from .registry import DETAILS, LISTS

if TYPE_CHECKING:
    from ..clients.base import BaseClient
    from ..response import Page

DEFAULT_PAGE = 1
DEFAULT_PAGE_SIZE = 20
MAX_PAGE_SIZE = 200


def _model(name: Optional[str]) -> Optional[type]:
    return MODELS.get(name) if name else None


class BaseListCore:
    def __init__(self, client: "BaseClient", *, model: Optional[str] = None, filter: Optional[str] = None,
                 sort: Optional[str] = None, list_name: str = "") -> None:
        self.client = client
        self.model_cls = _model(model)
        self._model_name = model
        self._filter = FilterModifier(getattr(_filters, filter, None) if filter else None)
        self._sort = SortModifier(getattr(_sorts, sort, None) if sort else None)
        self._select = SelectModifier(self.model_cls)
        self._page = DEFAULT_PAGE
        self._page_size = DEFAULT_PAGE_SIZE
        self.list_name = list_name

    @classmethod
    def from_registry(cls, client: "BaseClient", name: str, **overrides: Any) -> "BaseListCore":
        spec = dict(LISTS[name])
        spec.update(overrides)
        return cls(client, model=spec["model"], filter=spec["filter"], sort=spec["sort"], list_name=spec["list_name"])

    @property
    def resource_url(self) -> str:
        base = self.client.resource_url.rstrip("/")
        return f"{base}/{self.list_name}" if self.list_name else base

    # fluent
    def filter(self, fn: Callable[[Any], Any]) -> "BaseListCore":
        self._filter.filter(fn)
        return self

    def sort(self, *fns: Callable[[Any], Any]) -> "BaseListCore":
        self._sort.sort(*fns)
        return self

    def page(self, page: int = DEFAULT_PAGE) -> "BaseListCore":
        self._page = page
        return self

    def page_size(self, page_size: int = DEFAULT_PAGE_SIZE) -> "BaseListCore":
        self._page_size = page_size
        return self

    def select(self, *paths: str) -> "BaseListCore":
        """Vrátit jen vybrané vlastnosti (parametr select) – obdoba Get(selector) v C#."""
        self._select.select(*paths)
        return self

    def get_query_parameters(self) -> Dict[str, Any]:
        params: Dict[str, Any] = {"page": self._page, "pageSize": self._page_size}
        params.update(self._filter.get_query_parameters())
        params.update(self._sort.get_query_parameters())
        params.update(self._select.get_query_parameters())
        return params

    @property
    def _spec(self) -> str:
        return f"page:model:{self._model_name}" if self.model_cls else "page:any"


class BaseList(BaseListCore):
    def get(self) -> "Page":
        return self.client._get(self.resource_url, self._spec, self.get_query_parameters())

    def iterate(self, page_size: int = MAX_PAGE_SIZE) -> Iterator[Any]:
        """Projde všechny stránky (rozšíření oproti C# SDK)."""
        self._page_size = page_size
        page_no = self._page
        while True:
            self._page = page_no
            result = self.get()
            yield from result.items
            if not result.items or page_no >= result.total_pages:
                return
            page_no += 1


class BaseDetail:
    def __init__(self, client: "BaseClient", *, model: Optional[str] = None, detail_name: str = "") -> None:
        self.client = client
        self.model_cls = _model(model)
        self._model_name = model
        self._select = SelectModifier(self.model_cls)
        self.detail_name = detail_name

    @classmethod
    def from_registry(cls, client: "BaseClient", name: str, *args: Any, **kwargs: Any) -> "BaseDetail":
        spec = DETAILS[name]
        obj = cls(client, *args, model=spec["model"], detail_name=spec["detail_name"], **kwargs)
        if isinstance(obj, ExpandableDetail):
            obj.set_expand(spec.get("expand"))
        return obj

    @property
    def resource_url(self) -> str:
        base = self.client.resource_url.rstrip("/")
        name = self.detail_name.strip("/")
        return f"{base}/{name}" if name else base

    def select(self, *paths: str) -> "BaseDetail":
        self._select.select(*paths)
        return self

    def get_query_parameters(self) -> Dict[str, Any]:
        return dict(self._select.get_query_parameters())

    def _detail_url(self) -> str:
        return self.resource_url

    def get(self) -> Any:
        spec = f"model:{self._model_name}" if self.model_cls else "any"
        return self.client._get(self._detail_url(), spec, self.get_query_parameters())


class EntityDetail(BaseDetail):
    def __init__(self, client: "BaseClient", id: Optional[int] = None, **kwargs: Any) -> None:
        super().__init__(client, **kwargs)
        if id is not None and id <= 0:
            raise ValueError("Detail id has to be greater than 0.")
        self.id = id

    def _detail_url(self) -> str:
        return f"{self.resource_url}/{self.id}" if self.id is not None else self.resource_url


class ExpandableDetail(EntityDetail):
    def __init__(self, client: "BaseClient", id: Optional[int] = None, **kwargs: Any) -> None:
        super().__init__(client, id, **kwargs)
        self._expand = ExpandModifier(None)

    def set_expand(self, expand_name: Optional[str]) -> None:
        self._expand = ExpandModifier(getattr(_expands, expand_name, None) if expand_name else None)

    def include(self, *items: Any) -> "ExpandableDetail":
        """include(lambda e: e.partner, lambda e: e.items.price_list_item) nebo include("Partner", "Items.PriceListItem")."""
        self._expand.include(*items)
        return self

    def get_query_parameters(self) -> Dict[str, Any]:
        params = super().get_query_parameters()
        params.update(self._expand.get_query_parameters())
        return params


def make_list(client: "BaseClient", name: str, **overrides: Any) -> BaseList:
    return BaseList.from_registry(client, name, **overrides)  # type: ignore[return-value]


def make_detail(client: "BaseClient", name: str, id: Optional[int] = None) -> BaseDetail:
    base = DETAILS[name]["base"]
    if base == "ExpandableDetail":
        return ExpandableDetail.from_registry(client, name, id)
    if base == "EntityDetail":
        return EntityDetail.from_registry(client, name, id)
    return BaseDetail.from_registry(client, name)
