"""Modely skupiny account – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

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
class AgendaAgreementModel(IdokladModel):
    version: Optional[str] = model_field('Version', 'str', None)
    agreement_type: Union[E.AgreementType, int] = model_field('AgreementType', 'enum:AgreementType', E.AgreementType.GdprCookies)
    status: Union[E.AgreementStatus, int] = model_field('Status', 'enum:AgreementStatus', 0)


@register
@dataclass
class AgendaAiCreditsGetModel(IdokladModel):
    ai_credit_count: int = model_field('AiCreditCount', 'int', 0)
    start_ai_credit_count: int = model_field('StartAiCreditCount', 'int', 0)
    expiring_ai_credit_count: int = model_field('ExpiringAiCreditCount', 'int', 0)
    date_expiring_ai_credit: Union[datetime, date] = model_field('DateExpiringAiCredit', 'datetime', None)


@register
@dataclass
class AgendaContactGetModel(IdokladModel):
    city: Optional[str] = model_field('City', 'str', None)
    country_id: int = model_field('CountryId', 'int', 0)
    email: Optional[str] = model_field('Email', 'str', None)
    fax: Optional[str] = model_field('Fax', 'str', None)
    has_no_identification_number: bool = model_field('HasNoIdentificationNumber', 'bool', False)
    identification_number: Optional[str] = model_field('IdentificationNumber', 'str', None)
    mobile: Optional[str] = model_field('Mobile', 'str', None)
    phone: Optional[str] = model_field('Phone', 'str', None)
    postal_code: Optional[str] = model_field('PostalCode', 'str', None)
    street: Optional[str] = model_field('Street', 'str', None)
    vat_identification_number: Optional[str] = model_field('VatIdentificationNumber', 'str', None)
    vat_identification_number_sk: Optional[str] = model_field('VatIdentificationNumberSk', 'str', None)
    www: Optional[str] = model_field('Www', 'str', None)


@register
@dataclass
class AgendaContactPatchModel(ValidatableModel):
    city: Optional[str] = model_field('City', 'str', None, validators=(V.StringLength(50), V.NotEmptyString(),))
    fax: Optional[str] = model_field('Fax', 'str', None, validators=(V.StringLength(20),))
    identification_number: Optional[str] = model_field('IdentificationNumber', 'str', None, validators=(V.StringLength(20), V.RequiredIf('HasNoIdentificationNumber', False), V.IdentificationNumberPatch('HasNoIdentificationNumber'),))
    has_no_identification_number: Optional[bool] = model_field('HasNoIdentificationNumber', 'bool', None, validators=(V.RequiredIfHasValue('IdentificationNumber'),))
    mobile: Optional[str] = model_field('Mobile', 'str', None, validators=(V.StringLength(20),))
    phone: Optional[str] = model_field('Phone', 'str', None, validators=(V.StringLength(20),))
    postal_code: Optional[str] = model_field('PostalCode', 'str', None, validators=(V.StringLength(11), V.NotEmptyString(),))
    street: Optional[str] = model_field('Street', 'str', None, validators=(V.StringLength(100), V.NotEmptyString(),))
    vat_identification_number: Optional[str] = model_field('VatIdentificationNumber', 'str', None, validators=(V.VatIdentificationNumber(), V.NotEmptyString(),))
    vat_identification_number_sk: Optional[str] = model_field('VatIdentificationNumberSk', 'str', None, validators=(V.StringLength(20), V.VatIdentificationNumberSk(),))
    www: Optional[str] = model_field('Www', 'str', None, validators=(V.StringLength(50),))


@register
@dataclass
class AgendaDeleteRequestPostModel(ValidatableModel):
    is_competing_product_reason: bool = model_field('IsCompetingProductReason', 'bool', False)
    is_functions_reason: bool = model_field('IsFunctionsReason', 'bool', False)
    is_other_reason: bool = model_field('IsOtherReason', 'bool', False)
    is_price_reason: bool = model_field('IsPriceReason', 'bool', False)
    text_competing_product_reason: Optional[str] = model_field('TextCompetingProductReason', 'str', None, validators=(V.StringLength(50),))
    text_functions_reason: Optional[str] = model_field('TextFunctionsReason', 'str', None, validators=(V.StringLength(900),))
    text_other_reason: Optional[str] = model_field('TextOtherReason', 'str', None, validators=(V.StringLength(900),))


@register
@dataclass
class AgendaEInvoiceGetModel(IdokladModel):
    include_all_attachments: bool = model_field('IncludeAllAttachments', 'bool', False)
    is_self_pdf_include_enabled: bool = model_field('IsSelfPdfIncludeEnabled', 'bool', False)


@register
@dataclass
class AgendaEInvoicePatchModel(IdokladModel):
    include_all_attachments: Optional[bool] = model_field('IncludeAllAttachments', 'bool', None)
    is_self_pdf_include_enabled: Optional[bool] = model_field('IsSelfPdfIncludeEnabled', 'bool', None)


@register
@dataclass
class AgendaGetModel(IdokladModel):
    agreements: Optional[List["AgendaAgreementModel"]] = model_field('Agreements', 'list:model:AgendaAgreementModel', None)
    allow_edit_exported: bool = model_field('AllowEditExported', 'bool', False)
    automatic_pair_payments_settings: Optional["AutomaticPairPaymentsSettingsGetModel"] = model_field('AutomaticPairPaymentsSettings', 'model:AutomaticPairPaymentsSettingsGetModel', None)
    bank_accounts: Optional[List["BankAccountGetModel"]] = model_field('BankAccounts', 'list:model:BankAccountGetModel', None)
    cash_registers: Optional[List["CashRegisterGetModel"]] = model_field('CashRegisters', 'list:model:CashRegisterGetModel', None)
    contact: Optional["AgendaContactGetModel"] = model_field('Contact', 'model:AgendaContactGetModel', None)
    count_of_decimals_for_amount: int = model_field('CountOfDecimalsForAmount', 'int', 0)
    count_of_decimals_for_price: int = model_field('CountOfDecimalsForPrice', 'int', 0)
    csw_customer_guid: Optional[str] = model_field('CswCustomerGuid', 'str', None)
    csw_customer_pin: Optional[str] = model_field('CswCustomerPin', 'str', None)
    default_currency_id: int = model_field('DefaultCurrencyId', 'int', 0)
    default_send_method: Union[E.SendType, int] = model_field('DefaultSendMethod', 'enum:SendType', E.SendType.AsPdf)
    delete_status: Union[E.AgendaDeleteStatus, int] = model_field('DeleteStatus', 'enum:AgendaDeleteStatus', E.AgendaDeleteStatus.None_)
    eet_regime: Union[E.EetRegime, int] = model_field('EetRegime', 'enum:EetRegime', E.EetRegime.None_)
    eic: Optional[str] = model_field('Eic', 'str', None)
    is_eet: bool = model_field('IsEet', 'bool', False)
    has_first_invoice: bool = model_field('HasFirstInvoice', 'bool', False)
    has_active_web_recurring_payments: bool = model_field('HasActiveWebRecurringPayments', 'bool', False)
    has_vat_code: bool = model_field('HasVatCode', 'bool', False)
    has_vat_regime_oss: bool = model_field('HasVatRegimeOss', 'bool', False)
    id: int = model_field('Id', 'int', 0)
    is_active_store_payment: bool = model_field('IsActiveStorePayment', 'bool', False)
    is_price_with_vat: bool = model_field('IsPriceWithVat', 'bool', False)
    is_registered_for_vat: bool = model_field('IsRegisteredForVat', 'bool', False)
    is_registered_for_vat_on_pay: bool = model_field('IsRegisteredForVatOnPay', 'bool', False)
    is_send_payment_confirmation: bool = model_field('IsSendPaymentConfirmation', 'bool', False)
    metadata: Optional["Metadata"] = model_field('Metadata', 'model:Metadata', None)
    name: Optional[str] = model_field('Name', 'str', None)
    preferred_price_type: Union[E.PriceType, int] = model_field('PreferredPriceType', 'enum:PriceType', E.PriceType.WithVat)
    preferred_vat_rate: Union[E.VatRateType, int] = model_field('PreferredVatRate', 'enum:VatRateType', E.VatRateType.Reduced1)
    purchase_settings: Optional["PurchaseSettingsGetModel"] = model_field('PurchaseSettings', 'model:PurchaseSettingsGetModel', None)
    register_record: Optional[str] = model_field('RegisterRecord', 'str', None)
    rounding_difference: Union[E.Round, int] = model_field('RoundingDifference', 'enum:Round', E.Round.Never)
    sales_settings: Optional["SalesSettingsGetModel"] = model_field('SalesSettings', 'model:SalesSettingsGetModel', None)
    send_reminder_settings: Optional["SendReminderSettingsGetModel"] = model_field('SendReminderSettings', 'model:SendReminderSettingsGetModel', None)
    subscription: Optional["SubscriptionGetModel"] = model_field('Subscription', 'model:SubscriptionGetModel', None)
    tax_subject_type: Union[E.TaxSubjectType, int] = model_field('TaxSubjectType', 'enum:TaxSubjectType', E.TaxSubjectType.Person)
    vat_period: Union[E.VatPeriod, int] = model_field('VatPeriod', 'enum:VatPeriod', 0)
    vat_registration_type: Union[E.VatRegistrationType, int] = model_field('VatRegistrationType', 'enum:VatRegistrationType', E.VatRegistrationType.NotVatPayer)
    inbox: Optional["AgendaInboxGetModel"] = model_field('Inbox', 'model:AgendaInboxGetModel', None)
    e_invoice_settings: Optional["AgendaEInvoiceGetModel"] = model_field('EInvoiceSettings', 'model:AgendaEInvoiceGetModel', None)
    ai_credits: Optional["AgendaAiCreditsGetModel"] = model_field('AiCredits', 'model:AgendaAiCreditsGetModel', None)


@register
@dataclass
class AgendaPatchModel(ValidatableModel):
    automatic_pair_payments_settings: Optional["AutomaticPairPaymentsSettingsPatchModel"] = model_field('AutomaticPairPaymentsSettings', 'model:AutomaticPairPaymentsSettingsPatchModel', None)
    contact: Optional["AgendaContactPatchModel"] = model_field('Contact', 'model:AgendaContactPatchModel', None)
    default_send_method: Optional[Union[E.SendType, int]] = model_field('DefaultSendMethod', 'enum:SendType', None)
    has_vat_code: Optional[bool] = model_field('HasVatCode', 'bool', None)
    has_vat_regime_oss: Optional[bool] = model_field('HasVatRegimeOss', 'bool', None)
    is_price_with_vat: Optional[bool] = model_field('IsPriceWithVat', 'bool', None)
    is_registered_for_vat_on_pay: Optional[bool] = model_field('IsRegisteredForVatOnPay', 'bool', None)
    is_send_payment_confirmation: Optional[bool] = model_field('IsSendPaymentConfirmation', 'bool', None)
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.NotEmptyString(), V.StringLength(200),))
    purchase_settings: Optional["PurchaseSettingsPatchModel"] = model_field('PurchaseSettings', 'model:PurchaseSettingsPatchModel', None)
    register_record: Optional[str] = model_field('RegisterRecord', 'str', None, validators=(V.StringLength(250),))
    rounding_difference: Optional[Union[E.Round, int]] = model_field('RoundingDifference', 'enum:Round', None)
    sales_settings: Optional["SalesSettingsPatchModel"] = model_field('SalesSettings', 'model:SalesSettingsPatchModel', None)
    send_reminder_settings: Optional["SendReminderSettingsPatchModel"] = model_field('SendReminderSettings', 'model:SendReminderSettingsPatchModel', None)
    tax_subject_type: Optional[Union[E.TaxSubjectType, int]] = model_field('TaxSubjectType', 'enum:TaxSubjectType', None)
    vat_period: Optional[Union[E.VatPeriod, int]] = model_field('VatPeriod', 'enum:VatPeriod', None)
    vat_registration_type: Optional[Union[E.VatRegistrationType, int]] = model_field('VatRegistrationType', 'enum:VatRegistrationType', None)
    inbox: Optional["AgendaInboxPatchModel"] = model_field('Inbox', 'model:AgendaInboxPatchModel', None)
    e_invoice_settings: Optional["AgendaEInvoicePatchModel"] = model_field('EInvoiceSettings', 'model:AgendaEInvoicePatchModel', None)


@register
@dataclass
class AutomaticPairPaymentsSettingsGetModel(IdokladModel):
    bank_statement_mail: Optional[str] = model_field('BankStatementMail', 'str', None)
    has_automatic_pair_payments: bool = model_field('HasAutomaticPairPayments', 'bool', False)


@register
@dataclass
class AutomaticPairPaymentsSettingsPatchModel(ValidatableModel):
    has_automatic_pair_payments: Optional[bool] = model_field('HasAutomaticPairPayments', 'bool', None)


@register
@dataclass
class LogoGetModel(IdokladModel):
    file_bytes: Optional[bytes] = model_field('FileBytes', 'bytes', None)


@register
@dataclass
class LogoPostModel(ValidatableModel):
    file_name: Optional[str] = model_field('FileName', 'str', None, validators=(V.LogoAndSignatureExtension(),))
    file_bytes: Optional[bytes] = model_field('FileBytes', 'bytes', None)
    high_resolution: bool = model_field('HighResolution', 'bool', False)


@register
@dataclass
class MySubscriptionGetModel(IdokladModel):
    csw_invoice_guid: Optional[str] = model_field('CswInvoiceGuid', 'str', None)
    csw_proforma_guid: Optional[str] = model_field('CswProformaGuid', 'str', None)
    currency_symbol: Optional[str] = model_field('CurrencySymbol', 'str', None)
    date_canceled: Union[datetime, date] = model_field('DateCanceled', 'datetime', None)
    date_created: Union[datetime, date] = model_field('DateCreated', 'datetime', None)
    date_from: Union[datetime, date] = model_field('DateFrom', 'datetime', None)
    date_to: Union[datetime, date] = model_field('DateTo', 'datetime', None)
    duration_type: Optional[Union[E.DurationType, int]] = model_field('DurationType', 'enum:DurationType', None)
    id: int = model_field('Id', 'int', 0)
    is_canceled: bool = model_field('IsCanceled', 'bool', False)
    is_trial: bool = model_field('IsTrial', 'bool', False)
    mobile_store_type: Optional[Union[E.MobileStoreType, int]] = model_field('MobileStoreType', 'enum:MobileStoreType', None)
    order_type: Optional[Union[E.OrderType, int]] = model_field('OrderType', 'enum:OrderType', None)
    payment_method: Optional[Union[E.PaymentMethodType, int]] = model_field('PaymentMethod', 'enum:PaymentMethodType', None)
    price_without_vat: Decimal = model_field('PriceWithoutVat', 'decimal', Decimal(0))
    price_with_vat: Decimal = model_field('PriceWithVat', 'decimal', Decimal(0))
    subscription_type: Union[E.SubscriptionType, int] = model_field('SubscriptionType', 'enum:SubscriptionType', E.SubscriptionType.Free)
    variable_symbol: Optional[str] = model_field('VariableSymbol', 'str', None)


@register
@dataclass
class PurchaseSettingsGetModel(IdokladModel):
    default_price_type: Union[E.PriceType, int] = model_field('DefaultPriceType', 'enum:PriceType', E.PriceType.WithVat)
    default_vat_code_id: Optional[int] = model_field('DefaultVatCodeId', 'int', None)
    default_vat_rate: Union[E.VatRateType, int] = model_field('DefaultVatRate', 'enum:VatRateType', E.VatRateType.Reduced1)


@register
@dataclass
class PurchaseSettingsPatchModel(ValidatableModel):
    default_price_type: Optional[Union[E.PriceType, int]] = model_field('DefaultPriceType', 'enum:PriceType', None)
    default_vat_code_id: Union[Optional[int], NullableProperty] = model_field('DefaultVatCodeId', 'int', None, nullable_property=True)
    default_vat_rate: Optional[Union[E.VatRateType, int]] = model_field('DefaultVatRate', 'enum:VatRateType', None)


@register
@dataclass
class RequestCompanyInfoChangePostModel(ValidatableModel):
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.Required(), V.StringLength(200), V.NotEmptyString(),))
    city: Optional[str] = model_field('City', 'str', None, validators=(V.Required(), V.StringLength(50),))
    has_no_identification_number: bool = model_field('HasNoIdentificationNumber', 'bool', False, validators=(V.Required(),))
    identification_number: Optional[str] = model_field('IdentificationNumber', 'str', None, validators=(V.RequiredIf('HasNoIdentificationNumber', False), V.IdentificationNumberPost('HasNoIdentificationNumber'), V.StringLength(20),))
    postal_code: Optional[str] = model_field('PostalCode', 'str', None, validators=(V.Required(), V.StringLength(11),))
    street: Optional[str] = model_field('Street', 'str', None, validators=(V.Required(), V.StringLength(100),))
    vat_identification_number: Optional[str] = model_field('VatIdentificationNumber', 'str', None, validators=(V.VatIdentificationNumber(),))
    vat_identification_number_sk: Optional[str] = model_field('VatIdentificationNumberSk', 'str', None, validators=(V.StringLength(20), V.VatIdentificationNumberSk(),))
    register_record: Optional[str] = model_field('RegisterRecord', 'str', None, validators=(V.StringLength(250),))
    vat_registration_type: Union[E.VatRegistrationType, int] = model_field('VatRegistrationType', 'enum:VatRegistrationType', E.VatRegistrationType.NotVatPayer, validators=(V.Required(),))
    password: Optional[str] = model_field('Password', 'str', None, validators=(V.Required(),))


@register
@dataclass
class RequestCompanyInfoResponseModel(IdokladModel):
    change_result: Union[E.RequestCompanyInfoChangeResult, int] = model_field('ChangeResult', 'enum:RequestCompanyInfoChangeResult', E.RequestCompanyInfoChangeResult.Changed)
    email_address: Optional[str] = model_field('EmailAddress', 'str', None)


@register
@dataclass
class SalesSettingsGetModel(IdokladModel):
    default_invoice_maturity: int = model_field('DefaultInvoiceMaturity', 'int', 0)
    default_price_type: Union[E.PriceType, int] = model_field('DefaultPriceType', 'enum:PriceType', E.PriceType.WithVat)
    default_vat_code_id: Optional[int] = model_field('DefaultVatCodeId', 'int', None)
    default_vat_rate: Union[E.VatRateType, int] = model_field('DefaultVatRate', 'enum:VatRateType', E.VatRateType.Reduced1)
    items_text_prefix: Optional[str] = model_field('ItemsTextPrefix', 'str', None)
    items_text_suffix: Optional[str] = model_field('ItemsTextSuffix', 'str', None)
    proforma_items_prefix_text: Optional[str] = model_field('ProformaItemsPrefixText', 'str', None)
    proforma_items_suffix_text: Optional[str] = model_field('ProformaItemsSuffixText', 'str', None)


@register
@dataclass
class SalesSettingsPatchModel(ValidatableModel):
    default_invoice_maturity: Optional[int] = model_field('DefaultInvoiceMaturity', 'int', None, validators=(V.Range(0, 2147483647),))
    default_price_type: Optional[Union[E.PriceType, int]] = model_field('DefaultPriceType', 'enum:PriceType', None)
    default_vat_code_id: Union[Optional[int], NullableProperty] = model_field('DefaultVatCodeId', 'int', None, nullable_property=True)
    default_vat_rate: Optional[Union[E.VatRateType, int]] = model_field('DefaultVatRate', 'enum:VatRateType', None)
    items_text_prefix: Optional[str] = model_field('ItemsTextPrefix', 'str', None)
    items_text_suffix: Optional[str] = model_field('ItemsTextSuffix', 'str', None)
    proforma_items_prefix_text: Optional[str] = model_field('ProformaItemsPrefixText', 'str', None)
    proforma_items_suffix_text: Optional[str] = model_field('ProformaItemsSuffixText', 'str', None)


@register
@dataclass
class SendReminderSettingsGetModel(IdokladModel):
    is_send_reminder: bool = model_field('IsSendReminder', 'bool', False)
    next_reminder_interval_in_days: int = model_field('NextReminderIntervalInDays', 'int', 0)
    reminder_days_after_maturity: int = model_field('ReminderDaysAfterMaturity', 'int', 0)
    reminder_min_value: Decimal = model_field('ReminderMinValue', 'decimal', Decimal(0))


@register
@dataclass
class SendReminderSettingsPatchModel(ValidatableModel):
    is_send_reminder: Optional[bool] = model_field('IsSendReminder', 'bool', None)
    next_reminder_interval_in_days: Optional[int] = model_field('NextReminderIntervalInDays', 'int', None, validators=(V.Range(0, 2147483647),))
    reminder_days_after_maturity: Optional[int] = model_field('ReminderDaysAfterMaturity', 'int', None, validators=(V.Range(0, 2147483647),))
    reminder_min_value: Optional[Decimal] = model_field('ReminderMinValue', 'decimal', None, validators=(V.Range(0.0, 1.7976931348623157e308),))


@register
@dataclass
class SignatureGetModel(IdokladModel):
    file_bytes: Optional[bytes] = model_field('FileBytes', 'bytes', None)


@register
@dataclass
class SignaturePostModel(ValidatableModel):
    file_name: Optional[str] = model_field('FileName', 'str', None, validators=(V.LogoAndSignatureExtension(),))
    file_bytes: Optional[bytes] = model_field('FileBytes', 'bytes', None)


@register
@dataclass
class SubscriptionGetModel(IdokladModel):
    date_from: Optional[Union[datetime, date]] = model_field('DateFrom', 'datetime', None)
    date_to: Optional[Union[datetime, date]] = model_field('DateTo', 'datetime', None)
    is_trial: bool = model_field('IsTrial', 'bool', False)
    mobile_store_type: Union[E.MobileStoreType, int] = model_field('MobileStoreType', 'enum:MobileStoreType', E.MobileStoreType.None_)
    type: Optional[Union[E.SubscriptionType, int]] = model_field('Type', 'enum:SubscriptionType', None)


@register
@dataclass
class UserGetModel(IdokladModel):
    firstname: Optional[str] = model_field('Firstname', 'str', None)
    has_newsletter: bool = model_field('HasNewsletter', 'bool', False)
    id: int = model_field('Id', 'int', 0)
    is_verified: bool = model_field('IsVerified', 'bool', False)
    metadata: Optional["Metadata"] = model_field('Metadata', 'model:Metadata', None)
    phone: Optional[str] = model_field('Phone', 'str', None)
    rights: Union[E.UserRight, int] = model_field('Rights', 'enum:UserRight', E.UserRight.Admin)
    surname: Optional[str] = model_field('Surname', 'str', None)
    username: Optional[str] = model_field('Username', 'str', None)


@register
@dataclass
class UserPatchModel(ValidatableModel):
    firstname: Optional[str] = model_field('Firstname', 'str', None, validators=(V.StringLength(50),))
    has_newsletter: Optional[bool] = model_field('HasNewsletter', 'bool', None)
    phone: Optional[str] = model_field('Phone', 'str', None, validators=(V.StringLength(20),))
    surname: Optional[str] = model_field('Surname', 'str', None, validators=(V.StringLength(50),))


__all__ = ['AgendaAgreementModel', 'AgendaAiCreditsGetModel', 'AgendaContactGetModel', 'AgendaContactPatchModel', 'AgendaDeleteRequestPostModel', 'AgendaEInvoiceGetModel', 'AgendaEInvoicePatchModel', 'AgendaGetModel', 'AgendaPatchModel', 'AutomaticPairPaymentsSettingsGetModel', 'AutomaticPairPaymentsSettingsPatchModel', 'LogoGetModel', 'LogoPostModel', 'MySubscriptionGetModel', 'PurchaseSettingsGetModel', 'PurchaseSettingsPatchModel', 'RequestCompanyInfoChangePostModel', 'RequestCompanyInfoResponseModel', 'SalesSettingsGetModel', 'SalesSettingsPatchModel', 'SendReminderSettingsGetModel', 'SendReminderSettingsPatchModel', 'SignatureGetModel', 'SignaturePostModel', 'SubscriptionGetModel', 'UserGetModel', 'UserPatchModel']
