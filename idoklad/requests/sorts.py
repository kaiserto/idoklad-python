"""Řazení pro List().sort(...) – vygenerováno z C# SDK. Neupravovat ručně."""

from .modifiers.sort import SortBase, SortItem


class IdSort(SortBase):
    def __init__(self) -> None:
        super().__init__()
        self.id = SortItem('Id')


class SubscriptionSort(IdSort):
    def __init__(self) -> None:
        super().__init__()
        self.date_of_issue = SortItem('DateFrom')


class BankStatementSort(IdSort):
    def __init__(self) -> None:
        super().__init__()
        self.date_of_transaction = SortItem('DateOfTransaction')


class CashVoucherSort(IdSort):
    def __init__(self) -> None:
        super().__init__()
        self.date_of_transaction = SortItem('DateOfTransaction')


class ContactSort(IdSort):
    def __init__(self) -> None:
        super().__init__()
        self.company_name = SortItem('CompanyName')


class CreditNoteSort(IdSort):
    def __init__(self) -> None:
        super().__init__()
        self.date_of_issue = SortItem('DateOfIssue')
        self.document_number = SortItem('DocumentNumber')


class PurchasesPaymentSort(IdSort):
    def __init__(self) -> None:
        super().__init__()
        self.date_of_payment = SortItem('DateOfPayment')
        self.document_id = SortItem('DocumentId')


class SalesPaymentSort(IdSort):
    def __init__(self) -> None:
        super().__init__()
        self.date_of_payment = SortItem('DateOfPayment')
        self.document_id = SortItem('DocumentId')


class InboxSort(IdSort):
    def __init__(self) -> None:
        super().__init__()
        self.attachment_original_file_name = SortItem('AttachmentOriginalFileName')
        self.date_of_receiving = SortItem('DateOfReceiving')
        self.document_id = SortItem('DocumentId')
        self.document_number = SortItem('DocumentNumber')
        self.send_email = SortItem('SendEmail')
        self.status = SortItem('Status')
        self.subject = SortItem('Subject')
        self.type = SortItem('Type')


class IssuedDocumentPaymentSort(IdSort):
    def __init__(self) -> None:
        super().__init__()
        self.date_of_payment = SortItem('DateOfPayment')


class IssuedDocumentTemplateSort(IdSort):
    def __init__(self) -> None:
        super().__init__()
        self.company_name = SortItem('CompanyName')
        self.name = SortItem('Name')


class IssuedInvoiceSort(IdSort):
    def __init__(self) -> None:
        super().__init__()
        self.date_of_issue = SortItem('DateOfIssue')
        self.document_number = SortItem('DocumentNumber')


class IssuedTaxDocumentSort(IdSort):
    def __init__(self) -> None:
        super().__init__()
        self.date_of_issue = SortItem('DateOfIssue')
        self.date_of_taxing = SortItem('DateOfTaxing')
        self.document_number = SortItem('DocumentNumber')


class LogSort(IdSort):
    pass


class NotificationSort(SortBase):
    def __init__(self) -> None:
        super().__init__()
        self.date_created = SortItem('DateCreated')


class PriceListItemSort(IdSort):
    def __init__(self) -> None:
        super().__init__()
        self.code = SortItem('Code')
        self.name = SortItem('Name')


class ProformaInvoiceSort(IssuedInvoiceSort):
    pass


class ReceivedDocumentSort(IdSort):
    def __init__(self) -> None:
        super().__init__()
        self.document_type = SortItem('DocumentType')
        self.document_number = SortItem('DocumentNumber')
        self.date_of_receiving = SortItem('DateOfReceiving')


class ReceivedDocumentPaymentSort(IdSort):
    def __init__(self) -> None:
        super().__init__()
        self.date_of_payment = SortItem('DateOfPayment')


class ReceivedInvoiceSort(IdSort):
    def __init__(self) -> None:
        super().__init__()
        self.date_of_issue = SortItem('DateOfIssue')
        self.date_of_receiving = SortItem('DateOfReceiving')
        self.document_number = SortItem('DocumentNumber')


class ReceivedReceiptSort(IdSort):
    def __init__(self) -> None:
        super().__init__()
        self.date_of_issue = SortItem('DateOfIssue')
        self.description = SortItem('Description')


class RecurringInvoiceSort(IdSort):
    def __init__(self) -> None:
        super().__init__()
        self.template_name = SortItem('TemplateName')
        self.company_name = SortItem('CompanyName')


class RegisteredSaleSort(IdSort):
    def __init__(self) -> None:
        super().__init__()
        self.date_of_sale = SortItem('DateOfSale')


class BankStatementReportSort(IdSort):
    def __init__(self) -> None:
        super().__init__()
        self.date_of_transaction = SortItem('DateOfTransaction')


class SalesOrderSort(IdSort):
    def __init__(self) -> None:
        super().__init__()
        self.date_of_issue = SortItem('DateOfIssue')
        self.document_number = SortItem('DocumentNumber')


class SalesReceiptSort(IdSort):
    def __init__(self) -> None:
        super().__init__()
        self.date_of_issue = SortItem('DateOfIssue')
        self.document_number = SortItem('DocumentNumber')
        self.name = SortItem('Name')
        self.partner_name = SortItem('PartnerName')
        self.sales_pos_equipment_designation = SortItem('SalesPosEquipmentDesignation')


class UnpairedDocumentSort(IdSort):
    def __init__(self) -> None:
        super().__init__()
        self.date_of_issue = SortItem('DateOfIssue')


__all__ = ['IdSort', 'SubscriptionSort', 'BankStatementSort', 'CashVoucherSort', 'ContactSort', 'CreditNoteSort', 'PurchasesPaymentSort', 'SalesPaymentSort', 'InboxSort', 'IssuedDocumentPaymentSort', 'IssuedDocumentTemplateSort', 'IssuedInvoiceSort', 'IssuedTaxDocumentSort', 'LogSort', 'NotificationSort', 'PriceListItemSort', 'ProformaInvoiceSort', 'ReceivedDocumentSort', 'ReceivedDocumentPaymentSort', 'ReceivedInvoiceSort', 'ReceivedReceiptSort', 'RecurringInvoiceSort', 'RegisteredSaleSort', 'BankStatementReportSort', 'SalesOrderSort', 'SalesReceiptSort', 'UnpairedDocumentSort']
