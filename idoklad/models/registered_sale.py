"""Modely skupiny registered_sale – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal
from typing import Any, Dict, List, Optional, Union

from .. import enums as E
from .. import validation as V
from .base import IdokladModel, NullableProperty, model_field, register
from .base_models import ValidatableModel


@register
@dataclass
class EKasaApiModel(IdokladModel):
    is_registered: bool = model_field('IsRegistered', 'bool', False)


@register
@dataclass
class ElectronicRecordsOfSalesPostModel(ValidatableModel):
    eet_status: Optional[Union[E.ElectronicRecordsOfSalesStatus, int]] = model_field('EetStatus', 'enum:ElectronicRecordsOfSalesStatus', None)
    is_eet: bool = model_field('IsEet', 'bool', False, validators=(V.Required(),))
    registered_sale: Optional["RegisteredSaleInformationPostModel"] = model_field('RegisteredSale', 'model:RegisteredSaleInformationPostModel', None)
    eet_responsibility: Union[E.EetResponsibility, int] = model_field('EetResponsibility', 'enum:EetResponsibility', E.EetResponsibility.Idoklad, validators=(V.Required(),))


@register
@dataclass
class RegisterSaleResultGetModel(IdokladModel):
    state: Union[E.RegisteredSaleState, int] = model_field('State', 'enum:RegisteredSaleState', E.RegisteredSaleState.New)
    registered_sale: Optional["RegisteredSaleGetModel"] = model_field('RegisteredSale', 'model:RegisteredSaleGetModel', None)
    error_message: Optional[str] = model_field('ErrorMessage', 'str', None)


@register
@dataclass
class RegisteredSaleListGetModel(IdokladModel):
    cancelled_registered_sale_id: Optional[int] = model_field('CancelledRegisteredSaleId', 'int', None)
    cash_voucher_id: Optional[int] = model_field('CashVoucherId', 'int', None)
    date_of_answer: Union[datetime, date] = model_field('DateOfAnswer', 'datetime', None)
    date_of_sale: Union[datetime, date] = model_field('DateOfSale', 'datetime', None)
    date_of_send: Union[datetime, date] = model_field('DateOfSend', 'datetime', None)
    document_number: Optional[str] = model_field('DocumentNumber', 'str', None)
    document_type: Union[E.DocumentType, int] = model_field('DocumentType', 'enum:DocumentType', E.DocumentType.IssuedInvoice)
    pok: Optional[str] = model_field('Pok', 'str', None)
    id: int = model_field('Id', 'int', 0)
    is_canceled: bool = model_field('IsCanceled', 'bool', False)
    is_first_report: bool = model_field('IsFirstReport', 'bool', False)
    issued_invoice_id: Optional[int] = model_field('IssuedInvoiceId', 'int', None)
    issued_invoice_payment_id: Optional[int] = model_field('IssuedInvoicePaymentId', 'int', None)
    metadata: Optional["Metadata"] = model_field('Metadata', 'model:Metadata', None)
    total_with_vat: Decimal = model_field('TotalWithVat', 'decimal', Decimal(0))
    total_advance_payment: Decimal = model_field('TotalAdvancePayment', 'decimal', Decimal(0))
    total_from_advance_payment: Decimal = model_field('TotalFromAdvancePayment', 'decimal', Decimal(0))
    receipt_number: Optional[str] = model_field('ReceiptNumber', 'str', None)
    sales_office_designation: int = model_field('SalesOfficeDesignation', 'int', 0)
    sales_pos_equipment_designation: Optional[str] = model_field('SalesPosEquipmentDesignation', 'str', None)
    sales_pos_equipment_id: Optional[int] = model_field('SalesPosEquipmentId', 'int', None)
    sales_receipt_id: Optional[int] = model_field('SalesReceiptId', 'int', None)
    status: Union[E.RegisteredSaleState, int] = model_field('Status', 'enum:RegisteredSaleState', E.RegisteredSaleState.New)
    uuid: str = model_field('Uuid', 'str', None)


@register
@dataclass
class RegisteredSaleGetModel(RegisteredSaleListGetModel):
    cancelled_registered_sale: Optional["RegisteredSaleGetModel"] = model_field('CancelledRegisteredSale', 'model:RegisteredSaleGetModel', None)
    cash_voucher: Optional["CashVoucherGetModel"] = model_field('CashVoucher', 'model:CashVoucherGetModel', None)
    issued_invoice: Optional["IssuedInvoiceGetModel"] = model_field('IssuedInvoice', 'model:IssuedInvoiceGetModel', None)
    issued_invoice_payment: Optional["PaymentIssuedDocumentPaymentGetModel"] = model_field('IssuedInvoicePayment', 'model:PaymentIssuedDocumentPaymentGetModel', None)
    sales_pos_equipment: Optional["SalesPosEquipmentGetModel"] = model_field('SalesPosEquipment', 'model:SalesPosEquipmentGetModel', None)
    sales_receipt: Optional["SalesReceiptGetModel"] = model_field('SalesReceipt', 'model:SalesReceiptGetModel', None)


@register
@dataclass
class RegisteredSaleInformationPostModel(ValidatableModel):
    date_of_answer: Union[datetime, date] = model_field('DateOfAnswer', 'datetime', None, validators=(V.Required(),))
    date_of_sale: Union[datetime, date] = model_field('DateOfSale', 'datetime', None, validators=(V.Required(),))
    date_of_send: Union[datetime, date] = model_field('DateOfSend', 'datetime', None, validators=(V.Required(),))
    pok: Optional[str] = model_field('Pok', 'str', None, validators=(V.Required(), V.RegularExpression('^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-4[0-9a-fA-F]{3}-[89abAB][0-9a-fAF]{3}-[0-9a-fA-F]{12}-[0-9a-fA-F]{2}$'),))
    total_with_vat: Decimal = model_field('TotalWithVat', 'decimal', Decimal(0))
    total_advance_payment: Decimal = model_field('TotalAdvancePayment', 'decimal', Decimal(0))
    total_from_advance_payment: Decimal = model_field('TotalFromAdvancePayment', 'decimal', Decimal(0))
    receipt_number: Optional[str] = model_field('ReceiptNumber', 'str', None, validators=(V.Required(), V.RegularExpression(r'^[0-9a-zA-Z\\.,:;/#\\-_ ]{1,20}$'),))
    sales_office_designation: int = model_field('SalesOfficeDesignation', 'int', 0, validators=(V.Required(), V.RegularExpression('^[1-9][0-9]{0,5}$'),))
    sales_pos_equipment_id: Optional[int] = model_field('SalesPosEquipmentId', 'int', None, validators=(V.NullableForeignKey(),))
    uuid: str = model_field('Uuid', 'str', None, validators=(V.Required(),))


@register
@dataclass
class RegisteredSalePostModel(ValidatableModel):
    cancelled_registered_sale_id: Optional[int] = model_field('CancelledRegisteredSaleId', 'int', None, validators=(V.NullableForeignKey(),))
    date_of_answer: Union[datetime, date] = model_field('DateOfAnswer', 'datetime', None, validators=(V.Required(),))
    date_of_sale: Union[datetime, date] = model_field('DateOfSale', 'datetime', None, validators=(V.Required(),))
    date_of_send: Union[datetime, date] = model_field('DateOfSend', 'datetime', None, validators=(V.Required(),))
    pok: Optional[str] = model_field('Pok', 'str', None, validators=(V.Required(), V.RegularExpression('^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-4[0-9a-fA-F]{3}-[89abAB][0-9a-fAF]{3}-[0-9a-fA-F]{12}-[0-9a-fA-F]{2}$'),))
    is_canceled: bool = model_field('IsCanceled', 'bool', False)
    total_with_vat: Decimal = model_field('TotalWithVat', 'decimal', Decimal(0), validators=(V.Required(),))
    total_advance_payment: Decimal = model_field('TotalAdvancePayment', 'decimal', Decimal(0))
    total_from_advance_payment: Decimal = model_field('TotalFromAdvancePayment', 'decimal', Decimal(0))
    receipt_number: Optional[str] = model_field('ReceiptNumber', 'str', None, validators=(V.Required(),))
    sales_office_designation: int = model_field('SalesOfficeDesignation', 'int', 0, validators=(V.Required(),))
    sales_pos_equipment_id: Optional[int] = model_field('SalesPosEquipmentId', 'int', None, validators=(V.NullableForeignKey(),))
    uuid: str = model_field('Uuid', 'str', None, validators=(V.Required(),))


__all__ = ['EKasaApiModel', 'ElectronicRecordsOfSalesPostModel', 'RegisterSaleResultGetModel', 'RegisteredSaleListGetModel', 'RegisteredSaleGetModel', 'RegisteredSaleInformationPostModel', 'RegisteredSalePostModel']
