"""ApiResult, ApiBatchResult, Page – obdoba IdokladSdk.Response."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Generic, Iterator, List, Optional, TypeVar

from .enums import BatchResultType

T = TypeVar("T")


@dataclass
class ApiResult(Generic[T]):
    data: Optional[T] = None
    is_success: bool = True
    message: Optional[str] = None
    status_code: int = 200
    error_code: Any = 0

    def check_result(self) -> Optional[T]:
        if not self.is_success:
            from .exceptions import exception_for

            raise exception_for(self)
        return self.data


@dataclass
class ApiBatchResult(Generic[T]):
    results: List[ApiResult] = field(default_factory=list)

    @property
    def status(self) -> BatchResultType:
        if all(r.is_success for r in self.results):
            return BatchResultType.Success
        if all(not r.is_success for r in self.results):
            return BatchResultType.Failure
        return BatchResultType.PartialSuccess

    def check_result(self, accept_partial_success: bool = False) -> List[Optional[T]]:
        """Data všech výsledků (u neúspěšných None). Vyhodí výjimku při neúspěchu,
        a při částečném úspěchu, pokud accept_partial_success=False."""
        st = self.status
        if st == BatchResultType.Failure or (st == BatchResultType.PartialSuccess and not accept_partial_success):
            from .exceptions import IdokladSdkException

            raise IdokladSdkException(api_batch_result=self)
        return [r.data for r in self.results]


@dataclass
class Page(Generic[T]):
    items: List[T] = field(default_factory=list)
    total_items: int = 0
    total_pages: int = 0

    def __iter__(self) -> Iterator[T]:
        return iter(self.items)

    def __len__(self) -> int:
        return len(self.items)
