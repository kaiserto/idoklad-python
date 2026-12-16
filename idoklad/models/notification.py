"""Modely skupiny notification – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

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
class NewNotificationsCountGetModel(IdokladModel):
    new_notifications_count: int = model_field('NewNotificationsCount', 'int', 0)


@register
@dataclass
class NotificationChangeStatusGetModel(IdokladModel):
    id: int = model_field('Id', 'int', 0)
    status: Union[E.NotificationUserStatus, int] = model_field('Status', 'enum:NotificationUserStatus', E.NotificationUserStatus.New)


@register
@dataclass
class NotificationListGetModel(IdokladModel):
    body: Optional[str] = model_field('Body', 'str', None)
    notification_data: Optional["NotificationDataGetModel"] = model_field('NotificationData', 'model:NotificationDataGetModel', None)
    notification_type: Optional[str] = model_field('NotificationType', 'str', None)
    status: Union[E.NotificationUserStatus, int] = model_field('Status', 'enum:NotificationUserStatus', E.NotificationUserStatus.New)
    date_created: Union[datetime, date] = model_field('DateCreated', 'datetime', None)
    title: Optional[str] = model_field('Title', 'str', None)
    id: int = model_field('Id', 'int', 0)
    severity_type: Union[E.NotificationSeverityType, int] = model_field('SeverityType', 'enum:NotificationSeverityType', 0)
    type: Union[E.NotificationType, int] = model_field('Type', 'enum:NotificationType', E.NotificationType.Support)


@register
@dataclass
class NotificationDataGetModel(IdokladModel):
    pass


@register
@dataclass
class ApiLimitExceededNotificationV1GetModel(NotificationDataGetModel):
    limit_value: int = model_field('LimitValue', 'int', 0)
    actual_request_count: int = model_field('ActualRequestCount', 'int', 0)
    date_of_renewal: Union[datetime, date] = model_field('DateOfRenewal', 'datetime', None)
    is_exeeded: bool = model_field('IsExeeded', 'bool', False)


@register
@dataclass
class ApiLimitExceededNotificationV2GetModel(NotificationDataGetModel):
    limit_value: int = model_field('LimitValue', 'int', 0)
    actual_request_count: int = model_field('ActualRequestCount', 'int', 0)
    date_of_renewal: Union[datetime, date] = model_field('DateOfRenewal', 'datetime', None)
    is_exeeded: bool = model_field('IsExeeded', 'bool', False)
    is_premium: bool = model_field('IsPremium', 'bool', False)


@register
@dataclass
class BankStatementNotificationV1GetModel(NotificationDataGetModel):
    is_paired: bool = model_field('IsPaired', 'bool', False)
    variable_symbol: Optional[str] = model_field('VariableSymbol', 'str', None)
    partner_name: Optional[str] = model_field('PartnerName', 'str', None)
    amount: Decimal = model_field('Amount', 'decimal', Decimal(0))
    currency_symbol: Optional[str] = model_field('CurrencySymbol', 'str', None)
    bank_statement_id: int = model_field('BankStatementId', 'int', 0)
    paired_document_id: int = model_field('PairedDocumentId', 'int', 0)
    paired_document_type: Union[E.DocumentType, int] = model_field('PairedDocumentType', 'enum:DocumentType', E.DocumentType.IssuedInvoice)
    paired_invoice_document_number: Optional[str] = model_field('PairedInvoiceDocumentNumber', 'str', None)
    invoice_payment_status: Union[E.PaymentStatus, int] = model_field('InvoicePaymentStatus', 'enum:PaymentStatus', E.PaymentStatus.Unpaid)


@register
@dataclass
class DocumentLinkNotificationV1GetModel(NotificationDataGetModel):
    date_of_activation: Union[datetime, date] = model_field('DateOfActivation', 'datetime', None)
    document_id: int = model_field('DocumentId', 'int', 0)
    document_number: Optional[str] = model_field('DocumentNumber', 'str', None)
    document_type: Union[E.DocumentType, int] = model_field('DocumentType', 'enum:DocumentType', E.DocumentType.IssuedInvoice)
    recepient_email: Optional[str] = model_field('RecepientEmail', 'str', None)
    company_name: Optional[str] = model_field('CompanyName', 'str', None)


@register
@dataclass
class DocumentNumberExceededMessageModelV1GetModel(NotificationDataGetModel):
    recurring_setting_name: Optional[str] = model_field('RecurringSettingName', 'str', None)


@register
@dataclass
class EetCertificateExpireSoonNotificationV1GetModel(NotificationDataGetModel):
    name: Optional[str] = model_field('Name', 'str', None)
    expire_date: Union[datetime, date] = model_field('ExpireDate', 'datetime', None)


@register
@dataclass
class EetUnregisteredSalesNotificationV1GetModel(NotificationDataGetModel):
    count_unregistered: int = model_field('CountUnregistered', 'int', 0)


@register
@dataclass
class EetUnregisteredSalesNotificationV2GetModel(NotificationDataGetModel):
    document_id: int = model_field('DocumentId', 'int', 0)
    document_number: Optional[str] = model_field('DocumentNumber', 'str', None)
    document_type: Union[E.DocumentType, int] = model_field('DocumentType', 'enum:DocumentType', E.DocumentType.IssuedInvoice)
    status: Union[E.RegisteredSaleStatus, int] = model_field('Status', 'enum:RegisteredSaleStatus', E.RegisteredSaleStatus.New)


@register
@dataclass
class InboxMailAttachmentCreatedMessageModelV1GetModel(NotificationDataGetModel):
    file_name: Optional[str] = model_field('FileName', 'str', None)
    subject: Optional[str] = model_field('Subject', 'str', None)
    sender: Optional[str] = model_field('Sender', 'str', None)
    inbox_attachment_id: int = model_field('InboxAttachmentId', 'int', 0)


@register
@dataclass
class ProformaPaymentNotAccountedMessageModelV1GetModel(NotificationDataGetModel):
    date_of_payment: Union[datetime, date] = model_field('DateOfPayment', 'datetime', None)
    document_number: Optional[str] = model_field('DocumentNumber', 'str', None)
    proforma_id: int = model_field('ProformaId', 'int', 0)


@register
@dataclass
class RecurringInvoiceNotificationV1GetModel(NotificationDataGetModel):
    invoice_id: int = model_field('InvoiceId', 'int', 0)
    document_number: Optional[str] = model_field('DocumentNumber', 'str', None)
    purchaser_name: Optional[str] = model_field('PurchaserName', 'str', None)
    document_type: Union[E.DocumentType, int] = model_field('DocumentType', 'enum:DocumentType', E.DocumentType.IssuedInvoice)
    e_invoicing_status: Optional[Union[E.RecurringInvoiceDeliveryResult, int]] = model_field('EInvoicingStatus', 'enum:RecurringInvoiceDeliveryResult', None)


@register
@dataclass
class RecurringOrderNotificationV1GetModel(NotificationDataGetModel):
    payment_state: Optional[Union[E.RecurringPaymentState, int]] = model_field('PaymentState', 'enum:RecurringPaymentState', None)


@register
@dataclass
class ReferralExpiredSoonNotificationV1GetModel(NotificationDataGetModel):
    date_created: Union[datetime, date] = model_field('DateCreated', 'datetime', None)
    points: Decimal = model_field('Points', 'decimal', Decimal(0))


@register
@dataclass
class ReferralPointsManualNotificationV1GetModel(NotificationDataGetModel):
    points: Decimal = model_field('Points', 'decimal', Decimal(0))
    total_points: Decimal = model_field('TotalPoints', 'decimal', Decimal(0))


@register
@dataclass
class ReferralPromoCodeExpiredSoonNotificationV1GetModel(NotificationDataGetModel):
    amount: Decimal = model_field('Amount', 'decimal', Decimal(0))
    currency_symbol: Optional[str] = model_field('CurrencySymbol', 'str', None)
    date_expiration: Union[datetime, date] = model_field('DateExpiration', 'datetime', None)


@register
@dataclass
class RemindedInvoiceNotificationV1GetModel(NotificationDataGetModel):
    invoice_id: int = model_field('InvoiceId', 'int', 0)
    document_number: Optional[str] = model_field('DocumentNumber', 'str', None)
    purchaser_name: Optional[str] = model_field('PurchaserName', 'str', None)
    purchaser_mail: Optional[str] = model_field('PurchaserMail', 'str', None)
    document_type: Union[E.DocumentType, int] = model_field('DocumentType', 'enum:DocumentType', E.DocumentType.IssuedInvoice)


@register
@dataclass
class RemindersDisabledNotificationV1GetModel(NotificationDataGetModel):
    date_of_disabled: Union[datetime, date] = model_field('DateOfDisabled', 'datetime', None)


@register
@dataclass
class SupportNotificationV1GetModel(NotificationDataGetModel):
    author: Optional[str] = model_field('Author', 'str', None)
    date_of_action: Union[datetime, date] = model_field('DateOfAction', 'datetime', None)
    thread_guid: Optional[str] = model_field('ThreadGuid', 'str', None)
    thread_name: Optional[str] = model_field('ThreadName', 'str', None)
    thread_item_type: Union[E.ThreadItemType, int] = model_field('ThreadItemType', 'enum:ThreadItemType', E.ThreadItemType.Question)


@register
@dataclass
class VatPayerLimitReachedNotificationV1GetModel(NotificationDataGetModel):
    date_of_event: Union[datetime, date] = model_field('DateOfEvent', 'datetime', None)
    accounting_type: Union[E.AccountingType, int] = model_field('AccountingType', 'enum:AccountingType', E.AccountingType.Unspecified)
    legislation: Union[E.LegislationType, int] = model_field('Legislation', 'enum:LegislationType', 0)


@register
@dataclass
class VatPayerLimitReachedNotificationV2GetModel(NotificationDataGetModel):
    date_from: Union[datetime, date] = model_field('DateFrom', 'datetime', None)
    date_to: Union[datetime, date] = model_field('DateTo', 'datetime', None)
    vat_payer_notification_limit_type: Union[E.VatPayerNotificationLimitType, int] = model_field('VatPayerNotificationLimitType', 'enum:VatPayerNotificationLimitType', E.VatPayerNotificationLimitType.Lower)


@register
@dataclass
class NotificationPutModel(ValidatableModel):
    id: int = model_field('Id', 'int', 0, validators=(V.Required(),))
    status: Union[E.NotificationUserStatus, int] = model_field('Status', 'enum:NotificationUserStatus', E.NotificationUserStatus.New, validators=(V.Required(),))


__all__ = ['NewNotificationsCountGetModel', 'NotificationChangeStatusGetModel', 'NotificationListGetModel', 'NotificationDataGetModel', 'ApiLimitExceededNotificationV1GetModel', 'ApiLimitExceededNotificationV2GetModel', 'BankStatementNotificationV1GetModel', 'DocumentLinkNotificationV1GetModel', 'DocumentNumberExceededMessageModelV1GetModel', 'EetCertificateExpireSoonNotificationV1GetModel', 'EetUnregisteredSalesNotificationV1GetModel', 'EetUnregisteredSalesNotificationV2GetModel', 'InboxMailAttachmentCreatedMessageModelV1GetModel', 'ProformaPaymentNotAccountedMessageModelV1GetModel', 'RecurringInvoiceNotificationV1GetModel', 'RecurringOrderNotificationV1GetModel', 'ReferralExpiredSoonNotificationV1GetModel', 'ReferralPointsManualNotificationV1GetModel', 'ReferralPromoCodeExpiredSoonNotificationV1GetModel', 'RemindedInvoiceNotificationV1GetModel', 'RemindersDisabledNotificationV1GetModel', 'SupportNotificationV1GetModel', 'VatPayerLimitReachedNotificationV1GetModel', 'VatPayerLimitReachedNotificationV2GetModel', 'NotificationPutModel']
