"""Filtry pro List().filter(...) – vygenerováno z C# SDK. Neupravovat ručně."""

from .modifiers import filters as FI
from .modifiers.filters import FilterBase


class IdFilter(FilterBase):
    def __init__(self) -> None:
        super().__init__()
        self.id = FI.ContainIdFilterItem('Id')


class AgendaFilter(IdFilter):
    pass


class SubscriptionFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.date_from = FI.CompareFilterItem('DateFrom')  # DateTime
        self.is_canceled = FI.FilterItem('IsCanceled')  # bool


class UserFilter(IdFilter):
    pass


class BankAccountFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.currency_id = FI.FilterItem('CurrencyId')  # int


class BankStatementFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.bank_account_id = FI.FilterItem('BankAccountId')  # int
        self.document_number = FI.ContainFilterItem('DocumentNumber')  # string
        self.numeric_sequence_id = FI.FilterItem('NumericSequenceId')  # int
        self.status = FI.CompareFilterItem('Status')  # BankStatementPairingStatus
        self.movement_type = FI.CompareFilterItem('MovementType')  # MovementType
        self.date_of_transaction = FI.CompareFilterItem('DateOfTransaction')  # DateTime
        self.partner_name = FI.ContainFilterItem('PartnerName')  # string
        self.tag_ids = FI.ContainTagIdFilterItem('TagIds')


class CashRegisterFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.currency_id = FI.FilterItem('CurrencyId')  # int


class CashVoucherFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.cash_register_id = FI.FilterItem('CashRegisterId')  # int
        self.currency_id = FI.FilterItem('CurrencyId')  # int
        self.eet_status = FI.FilterItem('EetStatus')  # EetStatus
        self.exported = FI.CompareFilterItem('Exported')  # ExportedState
        self.is_eet = FI.FilterItem('IsEet')  # bool
        self.is_summary_sales_receipt = FI.CompareFilterItem('IsSummarySalesReceipt')  # bool
        self.movement_type = FI.CompareFilterItem('MovementType')  # MovementType
        self.date_last_change = FI.CompareFilterItem('DateLastChange')  # DateTime
        self.date_of_transaction = FI.CompareFilterItem('DateOfTransaction')  # DateTime
        self.document_number = FI.ContainFilterItem('DocumentNumber')  # string
        self.nick_name = FI.ContainFilterItem('NickName')  # string
        self.status = FI.CompareFilterItem('Status')  # CashVoucherDependencyStatus
        self.tag_ids = FI.ContainTagIdFilterItem('TagIds')


class ContactFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.date_last_change = FI.CompareFilterItem('DateLastChange')  # DateTime
        self.identification_number = FI.ContainFilterItem('IdentificationNumber')  # string
        self.company_name = FI.SemanticSearchFilterItem('CompanyName')  # string
        self.email = FI.ContainFilterItem('Email')  # string
        self.vat_identification_number = FI.ContainFilterItem('VatIdentificationNumber')  # string
        self.vat_identification_number_sk = FI.ContainFilterItem('VatIdentificationNumberSk')  # string


class CreditNoteFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.document_type = FI.FilterItem('DocumentType')  # CorrectedDocumentType
        self.credited_invoice_id = FI.FilterItem('CreditedInvoiceId')  # int
        self.e_invoice_channel = FI.FilterItem('EInvoiceChannel')  # EInvoiceChannel
        self.e_invoice_status = FI.FilterItem('EInvoiceStatus')  # EInvoiceStatus
        self.constant_symbol_id = FI.FilterItem('ConstantSymbolId')  # int
        self.currency_id = FI.FilterItem('CurrencyId')  # int
        self.date_last_change = FI.CompareFilterItem('DateLastChange')  # DateTime
        self.date_of_issue = FI.CompareFilterItem('DateOfIssue')  # DateTime
        self.date_of_maturity = FI.CompareFilterItem('DateOfMaturity')  # DateTime
        self.date_of_payment = FI.CompareFilterItem('DateOfPayment')  # DateTime
        self.date_of_taxing = FI.CompareFilterItem('DateOfTaxing')  # DateTime
        self.description = FI.ContainFilterItem('Description')  # string
        self.document_number = FI.ContainFilterItem('DocumentNumber')  # string
        self.exported = FI.FilterItem('Exported')  # ExportedState
        self.is_e_invoice = FI.FilterItem('IsEInvoice')  # bool
        self.is_paid = FI.FilterItem('IsPaid')  # bool
        self.payment_status = FI.FilterItem('PaymentStatus')  # PaymentStatus
        self.nick_name = FI.ContainFilterItem('NickName')  # string
        self.numeric_sequence_id = FI.FilterItem('NumericSequenceId')  # int
        self.partner_id = FI.FilterItem('PartnerId')  # int
        self.recurring_invoice_id = FI.FilterItem('RecurringInvoiceId')  # int
        self.tag_ids = FI.ContainTagIdFilterItem('TagIds')


class PurchasesPaymentFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.date_of_payment = FI.CompareFilterItem('DateOfPayment')  # DateTime
        self.document_id = FI.ContainArrayFilterItem('DocumentId')
        self.document_number = FI.ContainFilterItem('DocumentNumber')  # string
        self.document_type = FI.ContainFilterItem('DocumentType')  # PurchasePaymentForDocumentType
        self.partner_id = FI.FilterItem('PartnerId')  # int
        self.partner_name = FI.ContainFilterItem('PartnerName')  # string
        self.payment_option_id = FI.FilterItem('PaymentOptionId')  # int


class SalesPaymentFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.partner_id = FI.FilterItem('PartnerId')  # int
        self.partner_name = FI.ContainFilterItem('PartnerName')  # string
        self.payment_option_id = FI.FilterItem('PaymentOptionId')  # int
        self.date_of_payment = FI.CompareFilterItem('DateOfPayment')  # DateTime
        self.document_number = FI.ContainFilterItem('DocumentNumber')  # string
        self.document_type = FI.ContainFilterItem('DocumentType')  # ApiSalesPaymentForDocumentType
        self.document_id = FI.ContainArrayFilterItem('DocumentId')
        self.eet_status = FI.FilterItem('EetStatus')  # EetStatus
        self.is_eet = FI.FilterItem('IsEet')  # bool


class InboxFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.attachment_original_file_name = FI.ContainFilterItem('AttachmentOriginalFileName')  # string
        self.date_of_receiving = FI.CompareFilterItem('DateOfReceiving')  # DateTime
        self.document_id = FI.FilterItem('DocumentId')  # int
        self.document_number = FI.ContainFilterItem('DocumentNumber')  # string
        self.send_email = FI.ContainFilterItem('SendEmail')  # string
        self.status = FI.FilterItem('Status')  # InboxAttachmentStatus
        self.subject = FI.ContainFilterItem('Subject')  # string
        self.type = FI.FilterItem('Type')  # InboxAttachmentType


class IssuedDocumentPaymentFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.invoice_id = FI.FilterItem('InvoiceId')  # int
        self.payment_option_id = FI.FilterItem('PaymentOptionId')  # int
        self.partner_id = FI.FilterItem('PartnerId')  # int
        self.date_of_payment = FI.CompareFilterItem('DateOfPayment')  # DateTime
        self.eet_status = FI.FilterItem('EetStatus')  # EetStatus
        self.invoice_document_number = FI.ContainFilterItem('InvoiceDocumentNumber')  # string
        self.is_eet = FI.FilterItem('IsEet')  # bool
        self.partner = FI.ContainFilterItem('Partner')  # string


class PaymentsForIssuedTaxDocumentFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.partner_name = FI.ContainFilterItem('PartnerName')  # string
        self.date_of_payment = FI.CompareFilterItem('DateOfPayment')  # DateTime


class IssuedDocumentTemplateFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.currency_id = FI.FilterItem('CurrencyId')  # int
        self.partner_id = FI.FilterItem('Id')  # int
        self.name = FI.ContainFilterItem('Name')  # string
        self.document_type = FI.FilterItem('DocumentType')  # IssuedDocumentTemplateType
        self.date_last_change = FI.CompareFilterItem('DateLastChange')  # DateTime
        self.company_name = FI.ContainFilterItem('CompanyName')  # string


class IssuedInvoiceFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.e_invoice_channel = FI.FilterItem('EInvoiceChannel')  # EInvoiceChannel
        self.e_invoice_status = FI.FilterItem('EInvoiceStatus')  # EInvoiceStatus
        self.constant_symbol_id = FI.FilterItem('ConstantSymbolId')  # int
        self.currency_id = FI.FilterItem('CurrencyId')  # int
        self.date_last_change = FI.CompareFilterItem('DateLastChange')  # DateTime
        self.date_of_issue = FI.CompareFilterItem('DateOfIssue')  # DateTime
        self.date_of_maturity = FI.CompareFilterItem('DateOfMaturity')  # DateTime
        self.date_of_payment = FI.CompareFilterItem('DateOfPayment')  # DateTime
        self.date_of_taxing = FI.CompareFilterItem('DateOfTaxing')  # DateTime
        self.description = FI.SemanticSearchFilterItem('Description')  # string
        self.document_number = FI.ContainFilterItem('DocumentNumber')  # string
        self.exported = FI.FilterItem('Exported')  # ExportedState
        self.is_e_invoice = FI.FilterItem('IsEInvoice')  # bool
        self.is_paid = FI.FilterItem('IsPaid')  # bool
        self.payment_status = FI.FilterItem('PaymentStatus')  # PaymentStatus
        self.nick_name = FI.ContainFilterItem('NickName')  # string
        self.numeric_sequence_id = FI.FilterItem('NumericSequenceId')  # int
        self.partner_id = FI.FilterItem('PartnerId')  # int
        self.recurring_invoice_id = FI.FilterItem('RecurringInvoiceId')  # int
        self.tag_ids = FI.ContainTagIdFilterItem('TagIds')


class IssuedTaxDocumentFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.corrected_document_id = FI.FilterItem('CorrectedDocumentId')  # int?
        self.accounted_by_invoice_id = FI.FilterItem('AccountedByInvoiceId')  # int?
        self.currency_id = FI.FilterItem('CurrencyId')  # int
        self.date_of_issue = FI.CompareFilterItem('DateOfIssue')  # DateTime
        self.date_of_taxing = FI.CompareFilterItem('DateOfTaxing')  # DateTime
        self.document_number = FI.ContainFilterItem('DocumentNumber')  # string
        self.exported = FI.FilterItem('Exported')  # ExportedState
        self.is_e_invoice = FI.FilterItem('IsEInvoice')  # bool
        self.e_invoice_channel = FI.FilterItem('EInvoiceChannel')  # EInvoiceChannel
        self.e_invoice_status = FI.FilterItem('EInvoiceStatus')  # EInvoiceStatus
        self.nick_name = FI.ContainFilterItem('NickName')  # string
        self.partner_id = FI.FilterItem('PartnerId')  # int
        self.payment_id = FI.FilterItem('PaymentId')  # int
        self.proforma_invoice_id = FI.FilterItem('ProformaInvoiceId')  # int


class LogEntityFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.action_type = FI.FilterItem('ActionType')  # LogActionType
        self.date_from = FI.CompareFilterItem('DateFrom')  # DateTime
        self.date_to = FI.CompareFilterItem('DateTo')  # DateTime


class LogFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.action_type = FI.FilterItem('ActionType')  # LogActionType
        self.date_from = FI.CompareFilterItem('DateFrom')  # DateTime
        self.date_to = FI.CompareFilterItem('DateTo')  # DateTime
        self.entity_type = FI.FilterItem('EntityType')  # LogEntityType


class NotificationFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.date_created = FI.CompareFilterItem('DateCreated')  # DateTime
        self.severity_type = FI.FilterItem('SeverityType')  # NotificationSeverityType
        self.status = FI.FilterItem('Status')  # NotificationUserStatus
        self.type = FI.FilterItem('Type')  # NotificationType


class NumericSequenceFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.document_type = FI.FilterItem('DocumentType')  # NumericSequenceDocumentType
        self.is_default = FI.FilterItem('IsDefault')  # bool


class PriceListItemFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.code = FI.FilterItem('Code')  # string
        self.currency_id = FI.FilterItem('CurrencyId')  # int
        self.date_last_change = FI.CompareFilterItem('DateLastChange')  # DateTime
        self.has_stock_movement = FI.FilterItem('HasStockMovement')  # bool
        self.name = FI.SemanticSearchFilterItem('Name')  # string
        self.stock_balance = FI.CompareFilterItem('StockBalance')  # decimal


class ProformaInvoiceFilter(IssuedInvoiceFilter):
    pass


class BankFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.country_id = FI.FilterItem('CountryId')  # int
        self.date_last_change = FI.CompareFilterItem('DateLastChange')  # DateTime
        self.is_out_of_date = FI.FilterItem('IsOutOfDate')  # bool


class ConstantSymbolFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.country_id = FI.FilterItem('CountryId')  # int
        self.date_last_change = FI.CompareFilterItem('DateLastChange')  # DateTime


class CountryFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.code = FI.ContainFilterItem('Code')  # string
        self.currency_id = FI.FilterItem('CurrencyId')  # int
        self.date_last_change = FI.CompareFilterItem('DateLastChange')  # DateTime


class CurrencyFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.code = FI.ContainFilterItem('Code')  # string
        self.date_last_change = FI.CompareFilterItem('DateLastChange')  # DateTime


class ExchangeRateFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.currency_id = FI.FilterItem('CurrencyId')  # int
        self.date = FI.CompareFilterItem('Date')  # DateTime
        self.exchange_list_id = FI.FilterItem('ExchangeListId')  # int


class MeasureCodeFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.code = FI.ContainFilterItem('Code')  # string
        self.date_last_change = FI.CompareFilterItem('DateLastChange')  # DateTime


class PaymentOptionFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.date_last_change = FI.CompareFilterItem('DateLastChange')  # DateTime


class VatCodeFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.country_id = FI.FilterItem('CountryId')  # int
        self.date_validity_from = FI.CompareFilterItem('DateValidityFrom')  # DateTime
        self.date_validity_to = FI.CompareFilterItem('DateValidityTo')  # DateTime
        self.code = FI.ContainFilterItem('Code')  # string
        self.name = FI.ContainFilterItem('Name')  # string
        self.money_s3_code = FI.ContainFilterItem('MoneyS3Code')  # string
        self.money_s5_code = FI.ContainFilterItem('MoneyS5Code')  # string


class VatRateFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.country_id = FI.FilterItem('CountryId')  # int
        self.date_last_change = FI.CompareFilterItem('DateLastChange')  # DateTime
        self.date_validity_from = FI.CompareFilterItem('DateValidityFrom')  # DateTime
        self.date_validity_to = FI.CompareFilterItem('DateValidityTo')  # DateTime
        self.rate_type = FI.CompareFilterItem('Type')  # VatRateType


class VatReverseChargeCodeFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.code = FI.ContainFilterItem('Code')  # int
        self.date_last_change = FI.CompareFilterItem('DateLastChange')  # DateTime
        self.date_validity_from = FI.CompareFilterItem('DateValidityFrom')  # DateTime
        self.date_validity_to = FI.CompareFilterItem('DateValidityTo')  # DateTime


class ReceivedDocumentFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.document_type = FI.FilterItem('DocumentType')  # InboxAttachmentDocumentType
        self.document_number = FI.ContainFilterItem('DocumentNumber')  # string
        self.variable_symbol = FI.ContainFilterItem('VariableSymbol')  # string
        self.description = FI.ContainFilterItem('Description')  # string
        self.date_of_receiving = FI.CompareFilterItem('DateOfReceiving')  # DateTime
        self.partner_name = FI.ContainFilterItem('PartnerName')  # string
        self.partner_id = FI.FilterItem('PartnerId')  # int


class ReceivedDocumentPaymentFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.date_of_payment = FI.CompareFilterItem('DateOfPayment')  # DateTime
        self.invoice_id = FI.ContainArrayFilterItem('InvoiceId')
        self.partner_id = FI.FilterItem('PartnerId')  # int
        self.document_type = FI.FilterItem('DocumentType')  # ReceivedDocumentPaymentDocumentType
        self.payment_option_id = FI.FilterItem('PaymentOptionId')  # int
        self.invoice_document_number = FI.ContainFilterItem('InvoiceDocumentNumber')  # string
        self.partner = FI.ContainFilterItem('Partner')  # string


class ReceivedInvoiceFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.document_type = FI.FilterItem('DocumentType')  # ReceivedDocumentType
        self.is_e_invoice = FI.FilterItem('IsEInvoice')  # bool
        self.e_invoice_channel = FI.FilterItem('EInvoiceChannel')  # EInvoiceChannel
        self.currency_id = FI.FilterItem('CurrencyId')  # int
        self.date_last_changed = FI.CompareFilterItem('DateLastChanged')  # DateTime
        self.date_of_issue = FI.CompareFilterItem('DateOfIssue')  # DateTime
        self.date_of_payment = FI.CompareFilterItem('DateOfPayment')  # DateTime
        self.date_of_maturity = FI.CompareFilterItem('DateOfMaturity')  # DateTime
        self.date_of_taxing = FI.CompareFilterItem('DateOfTaxing')  # DateTime
        self.exported = FI.FilterItem('Exported')  # ExportedState
        self.description = FI.ContainFilterItem('Description')  # string
        self.nick_name = FI.ContainFilterItem('NickName')  # string
        self.numeric_sequence_id = FI.FilterItem('NumericSequenceId')  # int
        self.document_number = FI.ContainFilterItem('DocumentNumber')  # string
        self.payment_status = FI.FilterItem('PaymentStatus')  # PaymentStatus
        self.date_of_receiving = FI.CompareFilterItem('DateOfReceiving')  # DateTime
        self.supplier_id = FI.FilterItem('SupplierId')  # int
        self.variable_symbol = FI.FilterItem('VariableSymbol')  # string
        self.tag_ids = FI.ContainTagIdFilterItem('TagIds')


class ReceivedReceiptFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.currency_id = FI.FilterItem('CurrencyId')  # int
        self.date_last_change = FI.CompareFilterItem('DateLastChange')  # DateTime
        self.date_of_issue = FI.CompareFilterItem('DateOfIssue')  # DateTime
        self.description = FI.ContainFilterItem('Description')  # string
        self.document_number = FI.ContainFilterItem('DocumentNumber')  # string
        self.exported = FI.FilterItem('Exported')  # ExportedState
        self.status = FI.FilterItem('Status')  # ReceivedReceiptDependencyStatus
        self.partner_id = FI.FilterItem('PartnerId')  # int
        self.partner_name = FI.ContainFilterItem('PartnerName')  # string
        self.tag_ids = FI.ContainTagIdFilterItem('TagIds')


class RecurringInvoiceFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.currency_id = FI.FilterItem('CurrencyId')  # int
        self.date_last_change = FI.CompareFilterItem('DateLastChange')  # DateTime
        self.date_last_of_issue = FI.CompareFilterItem('DateOfLastIssue')  # DateTime
        self.description = FI.ContainFilterItem('Description')  # string
        self.document_type = FI.FilterItem('DocumentType')  # RecurringDocumentType
        self.is_e_invoice = FI.FilterItem('IsEInvoice')  # bool
        self.partner_id = FI.FilterItem('Id')  # int
        self.recurrence_count = FI.CompareFilterItem('RecurrenceCount')  # int
        self.recurrence_type = FI.FilterItem('RecurrenceType')  # RecurrenceType
        self.template_name = FI.ContainFilterItem('TemplateName')  # string
        self.company_name = FI.ContainFilterItem('CompanyName')  # string


class RegisteredSaleFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.sales_receipt_id = FI.NullableContainIdFilterItem('SalesReceiptId')
        self.cash_voucher_id = FI.NullableContainIdFilterItem('CashVoucherId')
        self.issued_invoice_id = FI.NullableContainIdFilterItem('IssuedInvoiceId')
        self.issued_invoice_payment_id = FI.NullableContainIdFilterItem('IssuedInvoicePaymentId')
        self.sales_pos_equipment_id = FI.NullableContainIdFilterItem('SalesPosEquipmentId')
        self.document_type = FI.FilterItem('DocumentType')  # DocumentType
        self.document_number = FI.ContainFilterItem('DocumentNumber')  # string
        self.date_of_sale = FI.CompareFilterItem('DateOfSale')  # DateTime


class BankStatementReportFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.bank_account_id = FI.FilterItem('BankAccountId')  # int
        self.document_number = FI.ContainFilterItem('DocumentNumber')  # string
        self.status = FI.CompareFilterItem('Status')  # BankStatementPairingStatus
        self.movement_type = FI.CompareFilterItem('MovementType')  # MovementType
        self.date_of_transaction = FI.CompareFilterItem('DateOfTransaction')  # DateTime
        self.partner_name = FI.ContainFilterItem('PartnerName')  # string
        self.tag_ids = FI.ContainTagIdFilterItem('TagIds')


class SalesOfficeFilter(IdFilter):
    pass


class SalesOrderFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.date_of_issue = FI.CompareFilterItem('DateOfIssue')  # DateTime
        self.date_of_expiration = FI.CompareFilterItem('DateOfExpiration')  # DateTime
        self.date_last_change = FI.CompareFilterItem('DateLastChange')  # DateTime
        self.exported = FI.FilterItem('Exported')  # ExportedState
        self.currency_id = FI.FilterItem('CurrencyId')  # int
        self.description = FI.ContainFilterItem('Description')  # string
        self.document_number = FI.ContainFilterItem('DocumentNumber')  # string
        self.nick_name = FI.ContainFilterItem('NickName')  # string
        self.partner_id = FI.FilterItem('PartnerId')  # int
        self.state = FI.FilterItem('State')  # SalesOrderState
        self.tag_ids = FI.ContainTagIdFilterItem('TagIds')


class SalesPosEquipmentFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.sales_pos_equipment_type = FI.FilterItem('SalesPosEquipmentType')  # SalesPosEquipmentType


class SalesReceiptFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.date_of_issue = FI.CompareFilterItem('DateOfIssue')  # DateTime
        self.document_number = FI.ContainFilterItem('DocumentNumber')  # string
        self.eet_status = FI.FilterItem('EetStatus')  # EetStatus
        self.exported = FI.FilterItem('Exported')  # ExportedState
        self.is_eet = FI.FilterItem('IsEet')  # bool
        self.name = FI.ContainFilterItem('Name')  # string
        self.partner_name = FI.ContainFilterItem('PartnerName')  # string
        self.sales_pos_equipment_id = FI.FilterItem('SalesPosEquipmentId')  # int
        self.tag_ids = FI.ContainTagIdFilterItem('TagIds')


class StockMovementFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.amount = FI.CompareFilterItem('Amount')  # decimal
        self.date_of_movement = FI.CompareFilterItem('DateOfMovement')  # DateTime
        self.price_list_item_id = FI.FilterItem('PriceListItemId')  # int


class TagFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.name = FI.ContainFilterItem('Name')  # string


class UnpairedDocumentFilter(IdFilter):
    def __init__(self) -> None:
        super().__init__()
        self.variable_symbol = FI.ContainFilterItem('VariableSymbol')  # string
        self.partner_id = FI.FilterItem('PartnerId')  # int
        self.partner_name = FI.ContainFilterItem('PartnerName')  # string
        self.document_type = FI.FilterItem('DocumentType')  # PairedDocumentType
        self.date_of_issue = FI.CompareFilterItem('DateOfIssue')  # DateTime
        self.currency_id = FI.FilterItem('CurrencyId')  # int
        self.total_amount_remaining_to_pay = FI.CompareFilterItem('TotalAmountRemainingToPay')  # decimal


__all__ = ['IdFilter', 'AgendaFilter', 'SubscriptionFilter', 'UserFilter', 'BankAccountFilter', 'BankStatementFilter', 'CashRegisterFilter', 'CashVoucherFilter', 'ContactFilter', 'CreditNoteFilter', 'PurchasesPaymentFilter', 'SalesPaymentFilter', 'InboxFilter', 'IssuedDocumentPaymentFilter', 'PaymentsForIssuedTaxDocumentFilter', 'IssuedDocumentTemplateFilter', 'IssuedInvoiceFilter', 'IssuedTaxDocumentFilter', 'LogEntityFilter', 'LogFilter', 'NotificationFilter', 'NumericSequenceFilter', 'PriceListItemFilter', 'ProformaInvoiceFilter', 'BankFilter', 'ConstantSymbolFilter', 'CountryFilter', 'CurrencyFilter', 'ExchangeRateFilter', 'MeasureCodeFilter', 'PaymentOptionFilter', 'VatCodeFilter', 'VatRateFilter', 'VatReverseChargeCodeFilter', 'ReceivedDocumentFilter', 'ReceivedDocumentPaymentFilter', 'ReceivedInvoiceFilter', 'ReceivedReceiptFilter', 'RecurringInvoiceFilter', 'RegisteredSaleFilter', 'BankStatementReportFilter', 'SalesOfficeFilter', 'SalesOrderFilter', 'SalesPosEquipmentFilter', 'SalesReceiptFilter', 'StockMovementFilter', 'TagFilter', 'UnpairedDocumentFilter']
