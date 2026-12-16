"""Modely skupiny bank_statement – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal
from typing import Any, Dict, List, Optional, Union

from .. import enums as E
from .. import validation as V
from .base import IdokladModel, NullableProperty, model_field, register
from .base_models import ValidatableModel
from .common import ItemPrices


@register
@dataclass
class BankMailNotificationHistoryGetModel(IdokladModel):
    id: int = model_field('Id', 'int', 0)
    bank_mail_history_id: int = model_field('BankMailHistoryId', 'int', 0)
    bank_statement_id: Optional[int] = model_field('BankStatementId', 'int', None)
    date_created: Union[datetime, date] = model_field('DateCreated', 'datetime', None)
    from_: Optional[str] = model_field('From', 'str', None)
    bank_code: Optional[str] = model_field('BankCode', 'str', None)
    status: Union[E.BankMailHistoryStatus, int] = model_field('Status', 'enum:BankMailHistoryStatus', E.BankMailHistoryStatus.Unprocessed)
    bank_pairing_status: Optional[Union[E.BankStatementPairingStatus, int]] = model_field('BankPairingStatus', 'enum:BankStatementPairingStatus', None)
    paid_amount: Optional[Decimal] = model_field('PaidAmount', 'decimal', None)
    currency_id: Optional[int] = model_field('CurrencyId', 'int', None)
    currency_symbol: Optional[str] = model_field('CurrencySymbol', 'str', None)


@register
@dataclass
class BankStatementPostModel(ValidatableModel):
    bank_account_id: int = model_field('BankAccountId', 'int', 0, validators=(V.RequiredNonDefault(),))
    constant_symbol_id: Optional[int] = model_field('ConstantSymbolId', 'int', None, validators=(V.NullableForeignKey(),))
    date_of_transaction: Union[datetime, date] = model_field('DateOfTransaction', 'datetime', None, validators=(V.Required(), V.DateGreaterOrEqualThan("1753-1-1"),))
    description: Optional[str] = model_field('Description', 'str', None)
    document_serial_number: int = model_field('DocumentSerialNumber', 'int', 0, validators=(V.Required(),))
    exchange_rate: Optional[Decimal] = model_field('ExchangeRate', 'decimal', None)
    exchange_rate_amount: Optional[Decimal] = model_field('ExchangeRateAmount', 'decimal', None)
    exported: Union[E.ExportedState, int] = model_field('Exported', 'enum:ExportedState', E.ExportedState.NotExported)
    is_income_tax: bool = model_field('IsIncomeTax', 'bool', False, validators=(V.Required(),))
    items: Optional[List["BankStatementItemPostModel"]] = model_field('Items', 'list:model:BankStatementItemPostModel', None, validators=(V.Required(), V.MinCollectionLength(1),))
    movement_type: Union[E.MovementType, int] = model_field('MovementType', 'enum:MovementType', 0, validators=(V.Required(),))
    paired_document: Optional["PairedDocumentPostModel"] = model_field('PairedDocument', 'model:PairedDocumentPostModel', None)
    partner_account_number: Optional[str] = model_field('PartnerAccountNumber', 'str', None, validators=(V.BankAccountNumber(), V.StringLength(50),))
    partner_bank_code: Optional[str] = model_field('PartnerBankCode', 'str', None, validators=(V.StringLength(10),))
    partner_iban: Optional[str] = model_field('PartnerIban', 'str', None, validators=(V.StringLength(50),))
    partner_id: Optional[int] = model_field('PartnerId', 'int', None, validators=(V.NullableForeignKey(),))
    partner_swift: Optional[str] = model_field('PartnerSwift', 'str', None, validators=(V.StringLength(11),))
    specific_symbol: Optional[str] = model_field('SpecificSymbol', 'str', None, validators=(V.StringLength(10),))
    tags: Optional[List[int]] = model_field('Tags', 'list:int', None)
    variable_symbol: Optional[str] = model_field('VariableSymbol', 'str', None, validators=(V.StringLength(10),))


@register
@dataclass
class BankStatementDefaultGetModel(BankStatementPostModel):
    vat_regime: Union[E.VatRegime, int] = model_field('VatRegime', 'enum:VatRegime', E.VatRegime.NonVatRegime)


@register
@dataclass
class BankStatementListGetModel(IdokladModel):
    bank_account_id: int = model_field('BankAccountId', 'int', 0)
    constant_symbol_id: Optional[int] = model_field('ConstantSymbolId', 'int', None)
    currency_id: int = model_field('CurrencyId', 'int', 0)
    date_of_transaction: Union[datetime, date] = model_field('DateOfTransaction', 'datetime', None)
    description: Optional[str] = model_field('Description', 'str', None)
    document_number: Optional[str] = model_field('DocumentNumber', 'str', None)
    document_serial_number: int = model_field('DocumentSerialNumber', 'int', 0)
    exchange_rate: Decimal = model_field('ExchangeRate', 'decimal', Decimal(0))
    exchange_rate_amount: Decimal = model_field('ExchangeRateAmount', 'decimal', Decimal(0))
    exported: Union[E.ExportedState, int] = model_field('Exported', 'enum:ExportedState', E.ExportedState.NotExported)
    id: int = model_field('Id', 'int', 0)
    is_income_tax: bool = model_field('IsIncomeTax', 'bool', False)
    issued_tax_document_id: Optional[int] = model_field('IssuedTaxDocumentId', 'int', None)
    items: Optional[List["BankStatementItemListGetModel"]] = model_field('Items', 'list:model:BankStatementItemListGetModel', None)
    metadata: Optional["Metadata"] = model_field('Metadata', 'model:Metadata', None)
    paired_document: Optional["PairedDocumentGetModel"] = model_field('PairedDocument', 'model:PairedDocumentGetModel', None)
    movement_type: Union[E.MovementType, int] = model_field('MovementType', 'enum:MovementType', 0)
    numeric_sequence_id: int = model_field('NumericSequenceId', 'int', 0)
    partner_account_number: Optional[str] = model_field('PartnerAccountNumber', 'str', None)
    partner_bank_code: Optional[str] = model_field('PartnerBankCode', 'str', None)
    partner_iban: Optional[str] = model_field('PartnerIban', 'str', None)
    partner_swift: Optional[str] = model_field('PartnerSwift', 'str', None)
    partner_id: Optional[int] = model_field('PartnerId', 'int', None)
    partner_name: Optional[str] = model_field('PartnerName', 'str', None)
    prices: Optional["Prices"] = model_field('Prices', 'model:Prices', None)
    specific_symbol: Optional[str] = model_field('SpecificSymbol', 'str', None)
    status: Union[E.BankStatementPairingStatus, int] = model_field('Status', 'enum:BankStatementPairingStatus', E.BankStatementPairingStatus.Unpaired)
    tags: Optional[List["TagDocumentListGetModel"]] = model_field('Tags', 'list:model:TagDocumentListGetModel', None)
    variable_symbol: Optional[str] = model_field('VariableSymbol', 'str', None)
    vat_regime: Union[E.VatRegime, int] = model_field('VatRegime', 'enum:VatRegime', E.VatRegime.NonVatRegime)


@register
@dataclass
class BankStatementGetModel(BankStatementListGetModel):
    bank_account: Optional["BankAccountGetModel"] = model_field('BankAccount', 'model:BankAccountGetModel', None)
    items: Optional[List["BankStatementItemGetModel"]] = model_field('Items', 'list:model:BankStatementItemGetModel', None)
    numeric_sequence: Optional["NumericSequenceGetModel"] = model_field('NumericSequence', 'model:NumericSequenceGetModel', None)
    constant_symbol: Optional["ConstantSymbolGetModel"] = model_field('ConstantSymbol', 'model:ConstantSymbolGetModel', None)
    currency: Optional["CurrencyGetModel"] = model_field('Currency', 'model:CurrencyGetModel', None)
    partner: Optional["ContactGetModel"] = model_field('Partner', 'model:ContactGetModel', None)
    tags: Optional[List["TagDocumentGetModel"]] = model_field('Tags', 'list:model:TagDocumentGetModel', None)


@register
@dataclass
class BankStatementItemListGetModel(IdokladModel):
    custom_vat: Optional[Decimal] = model_field('CustomVat', 'decimal', None)
    has_custom_vat: bool = model_field('HasCustomVat', 'bool', False)
    id: int = model_field('Id', 'int', 0)
    name: Optional[str] = model_field('Name', 'str', None)
    price: Decimal = model_field('Price', 'decimal', Decimal(0))
    prices: Optional["BankStatementItemPrices"] = model_field('Prices', 'model:BankStatementItemPrices', None)
    price_type: Union[E.PriceType, int] = model_field('PriceType', 'enum:PriceType', E.PriceType.WithVat)
    vat_code_id: Optional[int] = model_field('VatCodeId', 'int', None)
    vat_rate: Decimal = model_field('VatRate', 'decimal', Decimal(0))
    vat_rate_type: Union[E.VatRateType, int] = model_field('VatRateType', 'enum:VatRateType', E.VatRateType.Reduced1)


@register
@dataclass
class BankStatementItemGetModel(BankStatementItemListGetModel):
    vat_code: Optional["VatCodeGetModel"] = model_field('VatCode', 'model:VatCodeGetModel', None)


@register
@dataclass
class BankStatementItemPrices(ItemPrices):
    pass


@register
@dataclass
class BankStatementPairDocumentPostModel(ValidatableModel):
    bank_statement_id: int = model_field('BankStatementId', 'int', 0, validators=(V.RequiredNonDefault(),))
    document_type: Union[E.PairedDocumentType, int] = model_field('DocumentType', 'enum:PairedDocumentType', E.PairedDocumentType.IssuedInvoice, validators=(V.Required(),))
    document_id: int = model_field('DocumentId', 'int', 0, validators=(V.RequiredNonDefault(),))


@register
@dataclass
class BankStatementPairingPostModel(ValidatableModel):
    account_number: Optional[str] = model_field('AccountNumber', 'str', None, validators=(V.StringLength(50), V.RequiredIf('Iban', None), V.RequiredIf('Iban', ''), V.BankAccountNumber(),))
    amount: Decimal = model_field('Amount', 'decimal', Decimal(0), validators=(V.Required(), V.CannotEqual(0, 'The amount must be either positive or negative.'),))
    balance: Decimal = model_field('Balance', 'decimal', Decimal(0))
    bank_code: Optional[str] = model_field('BankCode', 'str', None, validators=(V.StringLength(10), V.RequiredIf('Iban', None), V.RequiredIf('Iban', ''),))
    constant_symbol: Optional[str] = model_field('ConstantSymbol', 'str', None, validators=(V.StringLength(4),))
    currency_code: Optional[str] = model_field('CurrencyCode', 'str', None, validators=(V.StringLength(3), V.Required(),))
    date_of_transaction: Optional[Union[datetime, date]] = model_field('DateOfTransaction', 'datetime', None)
    iban: Optional[str] = model_field('Iban', 'str', None, validators=(V.StringLength(50), V.RequiredIf('AccountNumber', None), V.RequiredIf('AccountNumber', ''),))
    message_for_partner: Optional[str] = model_field('MessageForPartner', 'str', None, validators=(V.StringLength(200),))
    movement_type: Union[E.MovementType, int] = model_field('MovementType', 'enum:MovementType', 0, validators=(V.Required(),))
    partner_account_number: Optional[str] = model_field('PartnerAccountNumber', 'str', None, validators=(V.BankAccountNumber(), V.StringLength(50),))
    partner_bank_code: Optional[str] = model_field('PartnerBankCode', 'str', None, validators=(V.StringLength(10),))
    partner_iban: Optional[str] = model_field('PartnerIban', 'str', None, validators=(V.StringLength(50),))
    specific_symbol: Optional[str] = model_field('SpecificSymbol', 'str', None, validators=(V.StringLength(10),))
    tags: Optional[List[int]] = model_field('Tags', 'list:int', None)
    variable_symbol: Optional[str] = model_field('VariableSymbol', 'str', None, validators=(V.StringLength(10), V.Required(),))


@register
@dataclass
class BankStatementPairingResult(IdokladModel):
    created_bank_statement: Optional["BankStatementGetModel"] = model_field('CreatedBankStatement', 'model:BankStatementGetModel', None)
    message: Optional[str] = model_field('Message', 'str', None)
    paired_invoice_id: int = model_field('PairedInvoiceId', 'int', 0)
    was_paired: bool = model_field('WasPaired', 'bool', False)


@register
@dataclass
class BankStatementItemPatchModel(ValidatableModel):
    custom_vat: Union[Optional[Decimal], NullableProperty] = model_field('CustomVat', 'decimal', None, nullable_property=True)
    id: int = model_field('Id', 'int', 0)
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.StringLength(200),))
    price: Optional[Decimal] = model_field('Price', 'decimal', None, validators=(V.DecimalGreaterThanZero(),))
    price_type: Optional[Union[E.PriceTypeWithoutOnlyBase, int]] = model_field('PriceType', 'enum:PriceTypeWithoutOnlyBase', None)
    vat_rate_type: Optional[Union[E.VatRateType, int]] = model_field('VatRateType', 'enum:VatRateType', None)
    vat_code_id: Union[Optional[int], NullableProperty] = model_field('VatCodeId', 'int', None, validators=(V.NullableForeignKey(),), nullable_property=True)


@register
@dataclass
class BankStatementPatchModel(ValidatableModel):
    bank_account_id: Optional[int] = model_field('BankAccountId', 'int', None, validators=(V.NullableForeignKey(),))
    constant_symbol_id: Union[Optional[int], NullableProperty] = model_field('ConstantSymbolId', 'int', None, validators=(V.NullableForeignKey(),), nullable_property=True)
    description: Optional[str] = model_field('Description', 'str', None)
    date_of_transaction: Optional[Union[datetime, date]] = model_field('DateOfTransaction', 'datetime', None, validators=(V.DateGreaterOrEqualThan("1753-1-1", True),))
    exchange_rate: Optional[Decimal] = model_field('ExchangeRate', 'decimal', None)
    exchange_rate_amount: Optional[Decimal] = model_field('ExchangeRateAmount', 'decimal', None)
    id: int = model_field('Id', 'int', 0, validators=(V.RequiredNonDefault(),))
    is_income_tax: Optional[bool] = model_field('IsIncomeTax', 'bool', None)
    items: Optional[List["BankStatementItemPatchModel"]] = model_field('Items', 'list:model:BankStatementItemPatchModel', None)
    paired_document: Optional["PairedDocumentPatchModel"] = model_field('PairedDocument', 'model:PairedDocumentPatchModel', None)
    partner_account_number: Optional[str] = model_field('PartnerAccountNumber', 'str', None, validators=(V.BankAccountNumber(), V.StringLength(50),))
    partner_bank_code: Optional[str] = model_field('PartnerBankCode', 'str', None, validators=(V.StringLength(10),))
    partner_iban: Optional[str] = model_field('PartnerIban', 'str', None, validators=(V.StringLength(50),))
    partner_swift: Optional[str] = model_field('PartnerSwift', 'str', None, validators=(V.StringLength(11),))
    partner_id: Union[Optional[int], NullableProperty] = model_field('PartnerId', 'int', None, validators=(V.NullableForeignKey(),), nullable_property=True)
    specific_symbol: Optional[str] = model_field('SpecificSymbol', 'str', None, validators=(V.StringLength(10),))
    tags: Optional[List[int]] = model_field('Tags', 'list:int', None)
    variable_symbol: Optional[str] = model_field('VariableSymbol', 'str', None, validators=(V.StringLength(10),))


@register
@dataclass
class BankStatementItemPostModel(ValidatableModel):
    custom_vat: Optional[Decimal] = model_field('CustomVat', 'decimal', None)
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.StringLength(200),))
    price: Decimal = model_field('Price', 'decimal', Decimal(0), validators=(V.Required(), V.DecimalGreaterThanZero(),))
    price_type: Union[E.PriceTypeWithoutOnlyBase, int] = model_field('PriceType', 'enum:PriceTypeWithoutOnlyBase', E.PriceTypeWithoutOnlyBase.WithVat, validators=(V.Required(),))
    vat_code_id: Optional[int] = model_field('VatCodeId', 'int', None, validators=(V.NullableForeignKey(),))
    vat_rate_type: Union[E.VatRateType, int] = model_field('VatRateType', 'enum:VatRateType', E.VatRateType.Reduced1, validators=(V.Required(),))


@register
@dataclass
class BankStatementItemRecountGetModel(IdokladModel):
    custom_vat: Optional[Decimal] = model_field('CustomVat', 'decimal', None)
    has_custom_vat: bool = model_field('HasCustomVat', 'bool', False)
    id: int = model_field('Id', 'int', 0)
    name: Optional[str] = model_field('Name', 'str', None)
    prices: Optional["ItemPrices"] = model_field('Prices', 'model:ItemPrices', None)
    price_type: Union[E.PriceType, int] = model_field('PriceType', 'enum:PriceType', E.PriceType.WithVat)
    vat_rate: Decimal = model_field('VatRate', 'decimal', Decimal(0))
    vat_rate_type: Union[E.VatRateType, int] = model_field('VatRateType', 'enum:VatRateType', E.VatRateType.Reduced1)


@register
@dataclass
class BankStatementItemRecountPostModel(ValidatableModel):
    custom_vat: Optional[Decimal] = model_field('CustomVat', 'decimal', None)
    price_type: Optional[Union[E.PriceType, int]] = model_field('PriceType', 'enum:PriceType', None, validators=(V.Required(),))
    id: int = model_field('Id', 'int', 0)
    name: Optional[str] = model_field('Name', 'str', None)
    unit_price: Optional[Decimal] = model_field('UnitPrice', 'decimal', None, validators=(V.Required(),))
    vat_rate_type: Optional[Union[E.VatRateType, int]] = model_field('VatRateType', 'enum:VatRateType', None, validators=(V.Required(),))


@register
@dataclass
class BankStatementRecountGetModel(IdokladModel):
    currency_id: int = model_field('CurrencyId', 'int', 0)
    exchange_rate: Decimal = model_field('ExchangeRate', 'decimal', Decimal(0))
    exchange_rate_amount: Decimal = model_field('ExchangeRateAmount', 'decimal', Decimal(0))
    items: Optional[List["BankStatementItemRecountGetModel"]] = model_field('Items', 'list:model:BankStatementItemRecountGetModel', None)
    prices: Optional["Prices"] = model_field('Prices', 'model:Prices', None)


@register
@dataclass
class BankStatementRecountPostModel(ValidatableModel):
    currency_id: int = model_field('CurrencyId', 'int', 0, validators=(V.RequiredNonDefault(),))
    date_of_transaction: Union[datetime, date] = model_field('DateOfTransaction', 'datetime', None, validators=(V.DateGreaterOrEqualThan("1753-1-1", True), V.Required(),))
    exchange_rate: Decimal = model_field('ExchangeRate', 'decimal', Decimal(0))
    exchange_rate_amount: Decimal = model_field('ExchangeRateAmount', 'decimal', Decimal(0))
    items: Optional[List["BankStatementItemRecountPostModel"]] = model_field('Items', 'list:model:BankStatementItemRecountPostModel', None, validators=(V.MinCollectionLength(1), V.Required(),))


__all__ = ['BankMailNotificationHistoryGetModel', 'BankStatementPostModel', 'BankStatementDefaultGetModel', 'BankStatementListGetModel', 'BankStatementGetModel', 'BankStatementItemListGetModel', 'BankStatementItemGetModel', 'BankStatementItemPrices', 'BankStatementPairDocumentPostModel', 'BankStatementPairingPostModel', 'BankStatementPairingResult', 'BankStatementItemPatchModel', 'BankStatementPatchModel', 'BankStatementItemPostModel', 'BankStatementItemRecountGetModel', 'BankStatementItemRecountPostModel', 'BankStatementRecountGetModel', 'BankStatementRecountPostModel']
