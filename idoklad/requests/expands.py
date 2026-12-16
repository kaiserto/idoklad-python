"""Expandy pro Detail().include(...) – vygenerováno z C# SDK. Neupravovat ručně."""

from .modifiers.expand import ExpandableEntity


class BankAccountExpand(ExpandableEntity):
    _children = {'bank': ('Bank', 'BankExpand')}


class BankExpand(ExpandableEntity):
    _children = {'country': ('Country', 'CountryExpand')}


class BankStatementExpand(ExpandableEntity):
    _children = {'numeric_sequence': ('NumericSequence', 'NumericSequenceExpand'), 'bank_account': ('BankAccount', 'BankAccountExpand'), 'constant_symbol': ('ConstantSymbol', 'ConstantSymbolExpand'), 'currency': ('Currency', 'CurrencyExpand'), 'items': ('Items', 'VatCodeItemExpand'), 'partner': ('Partner', 'ContactExpand'), 'tags': ('Tags', 'TagsExpand')}


class CashVoucherExpand(ExpandableEntity):
    _children = {'currency': ('Currency', 'CurrencyExpand'), 'partner': ('Partner', 'ContactExpand'), 'cash_register': ('CashRegister', 'CashRegisterExpand'), 'tags': ('Tags', 'TagsExpand')}


class ConstantSymbolExpand(ExpandableEntity):
    _children = {'country': ('Country', 'CountryExpand')}


class ContactExpand(ExpandableEntity):
    _children = {'bank': ('Bank', 'BankExpand'), 'country': ('Country', 'CountryExpand')}


class CountryExpand(ExpandableEntity):
    _children = {'currency': ('Currency', 'CurrencyExpand')}


class CreditNoteExpand(ExpandableEntity):
    _children = {'credited_invoice': ('CreditedInvoice', 'IssuedInvoiceExpand'), 'partner': ('Partner', 'ContactExpand'), 'currency': ('Currency', 'CurrencyExpand'), 'payment_option': ('PaymentOption', 'PaymentOptionExpand'), 'constant_symbol': ('ConstantSymbol', 'ConstantSymbolExpand'), 'vat_reverse_charge_code': ('VatReverseChargeCode', 'VatReverseChargeCodeExpand'), 'tags': ('Tags', 'TagsExpand')}


class CurrencyExpand(ExpandableEntity):
    _children = {}


class ExchangeRateExpand(ExpandableEntity):
    _children = {'currency': ('Currency', 'CurrencyExpand')}


class IssuedDocumentPaymentExpand(ExpandableEntity):
    _children = {'bank_statement': ('BankStatement', 'BankStatementExpand'), 'cash_voucher': ('CashVoucher', 'CashVoucherExpand'), 'currency': ('Currency', 'CurrencyExpand'), 'invoice': ('Invoice', 'IssuedInvoiceExpand'), 'payment_option': ('PaymentOption', 'PaymentOptionExpand')}


class IssuedDocumentTemplateExpand(ExpandableEntity):
    _children = {'bank_account': ('BankAccount', 'BankAccountExpand'), 'constant_symbol': ('ConstantSymbol', 'ConstantSymbolExpand'), 'currency': ('Currency', 'CurrencyExpand'), 'numeric_sequence': ('NumericSequence', 'NumericSequenceExpand'), 'payment_option': ('PaymentOption', 'PaymentOptionExpand'), 'vat_reverse_charge_code': ('VatReverseChargeCode', 'VatReverseChargeCodeExpand'), 'items': ('Items', 'IssuedDocumentTemplateItemExpand')}


class IssuedInvoiceExpand(ExpandableEntity):
    _children = {'constant_symbol': ('ConstantSymbol', 'ConstantSymbolExpand'), 'currency': ('Currency', 'CurrencyExpand'), 'items': ('Items', 'IssuedInvoiceItemExpand'), 'partner': ('Partner', 'ContactExpand'), 'payment_option': ('PaymentOption', 'PaymentOptionExpand'), 'sales_pos_equipment': ('SalesPosEquipment', 'SalesPosEquipmentExpand'), 'tags': ('Tags', 'TagsExpand'), 'vat_reverse_charge_code': ('VatReverseChargeCode', 'VatReverseChargeCodeExpand')}


class IssuedInvoiceItemExpand(ExpandableEntity):
    _children = {'price_list_item': ('PriceListItem', 'PriceListItemExpand')}


class IssuedTaxDocumentExpand(ExpandableEntity):
    _children = {'accounted_by_invoice': ('AccountedByInvoice', 'IssuedInvoiceExpand'), 'currency': ('Currency', 'CurrencyExpand'), 'items': ('Items', 'VatCodeItemExpand'), 'partner': ('Partner', 'ContactExpand'), 'payment': ('Payment', 'IssuedDocumentPaymentExpand'), 'proforma_invoice': ('ProformaInvoice', 'IssuedInvoiceExpand')}


class NumericSequenceExpand(ExpandableEntity):
    _children = {}


class PaymentOptionExpand(ExpandableEntity):
    _children = {}


class PriceListItemExpand(ExpandableEntity):
    _children = {'currency': ('Currency', 'CurrencyExpand')}


class ProformaInvoiceExpand(ExpandableEntity):
    _children = {'partner': ('Partner', 'ContactExpand'), 'currency': ('Currency', 'CurrencyExpand'), 'payment_option': ('PaymentOption', 'PaymentOptionExpand'), 'constant_symbol': ('ConstantSymbol', 'ConstantSymbolExpand'), 'sales_pos_equipment': ('SalesPosEquipment', 'SalesPosEquipmentExpand'), 'tags': ('Tags', 'TagsExpand'), 'items': ('Items', 'ProformaInvoiceItemExpand')}


class ProformaInvoiceItemExpand(ExpandableEntity):
    _children = {'price_list_item': ('PriceListItem', 'PriceListItemExpand')}


class ReceivedDocumentPaymentExpand(ExpandableEntity):
    _children = {'currency': ('Currency', 'CurrencyExpand'), 'invoice': ('Invoice', 'ReceivedInvoiceExpand'), 'payment_option': ('PaymentOption', 'PaymentOptionExpand')}


class ReceivedInvoiceExpand(ExpandableEntity):
    _children = {'items': ('Items', 'ReceivedInvoiceItemExpand'), 'partner': ('Partner', 'ContactExpand'), 'currency': ('Currency', 'CurrencyExpand'), 'payment_option': ('PaymentOption', 'PaymentOptionExpand'), 'vat_reverse_charge_code': ('VatReverseChargeCode', 'VatReverseChargeCodeExpand'), 'tags': ('Tags', 'TagsExpand')}


class ReceivedInvoiceItemExpand(ExpandableEntity):
    _children = {'price_list_item': ('PriceListItem', 'PriceListItemExpand')}


class ReceivedReceiptExpand(ExpandableEntity):
    _children = {'bank_statement': ('BankStatement', 'BankStatementExpand'), 'cash_voucher': ('CashVoucher', 'CashVoucherExpand'), 'currency': ('Currency', 'CurrencyExpand'), 'items': ('Items', 'ReceivedReceiptItemExpand'), 'partner': ('Partner', 'ContactExpand'), 'payment_option': ('PaymentOption', 'PaymentOptionExpand')}


class RegisteredSaleExpand(ExpandableEntity):
    _children = {'cancelled_registered_sale': ('CancelledRegisteredSale', 'RegisteredSaleExpand'), 'cash_voucher': ('CashVoucher', 'CashVoucherExpand'), 'issued_invoice': ('IssuedInvoice', 'IssuedInvoiceExpand'), 'issued_invoice_payment': ('IssuedInvoicePayment', 'IssuedDocumentPaymentExpand'), 'sales_pos_equipment': ('SalesPosEquipment', 'SalesPosEquipmentExpand'), 'sales_receipt': ('SalesReceipt', 'SalesReceiptExpand')}


class SalesDocumentPaymentForCreditNoteExpand(ExpandableEntity):
    _children = {'bank_statement': ('BankStatement', 'BankStatementExpand'), 'cash_voucher': ('CashVoucher', 'CashVoucherExpand'), 'credit_note': ('CreditNote', 'CreditNoteExpand'), 'currency': ('Currency', 'CurrencyExpand')}


class SalesDocumentPaymentForIssuedInvoiceExpand(ExpandableEntity):
    _children = {'bank_statement': ('BankStatement', 'BankStatementExpand'), 'cash_voucher': ('CashVoucher', 'CashVoucherExpand'), 'currency': ('Currency', 'CurrencyExpand'), 'issued_invoice': ('IssuedInvoice', 'IssuedInvoiceExpand')}


class SalesDocumentPaymentForProformaInvoiceExpand(ExpandableEntity):
    _children = {'accounted_by_invoice': ('AccountedByInvoice', 'IssuedInvoiceExpand'), 'bank_statement': ('BankStatement', 'BankStatementExpand'), 'cash_voucher': ('CashVoucher', 'CashVoucherExpand'), 'currency': ('Currency', 'CurrencyExpand'), 'issued_tax_document': ('IssuedTaxDocument', 'IssuedTaxDocumentExpand'), 'proforma_invoice': ('ProformaInvoice', 'ProformaInvoiceExpand')}


class SalesOrderExpand(ExpandableEntity):
    _children = {'partner': ('Partner', 'ContactExpand'), 'currency': ('Currency', 'CurrencyExpand'), 'items': ('Items', 'SalesOrderItemExpand'), 'payment_option': ('PaymentOption', 'PaymentOptionExpand'), 'tags': ('Tags', 'TagsExpand')}


class SalesOrderItemExpand(ExpandableEntity):
    _children = {'price_list_item': ('PriceListItem', 'PriceListItemExpand')}


class SalesPosEquipmentExpand(ExpandableEntity):
    _children = {'cash_register': ('CashRegister', 'CashRegisterExpand'), 'sales_office': ('SalesOffice', 'SalesOfficeExpand')}


class SalesReceiptExpand(ExpandableEntity):
    _children = {'partner': ('Partner', 'ContactExpand'), 'currency': ('Currency', 'CurrencyExpand'), 'sales_pos_equipment': ('SalesPosEquipment', 'SalesPosEquipmentExpand'), 'items': ('Items', 'SalesReceiptItemExpand'), 'payments': ('Payments', 'SalesReceiptPaymentExpand'), 'tags': ('Tags', 'TagsExpand')}


class SalesReceiptItemExpand(ExpandableEntity):
    _children = {'price_list_item': ('PriceListItem', 'PriceListItemExpand')}


class SalesReceiptPaymentExpand(ExpandableEntity):
    _children = {'payment_option': ('PaymentOption', 'PaymentOptionExpand')}


class StockMovementExpand(ExpandableEntity):
    _children = {'price_list_item': ('PriceListItem', 'PriceListItemExpand')}


class TagsExpand(ExpandableEntity):
    _children = {'tag': ('Tag', 'ExpandableEntity')}


class VatCodeExpand(ExpandableEntity):
    _children = {'country': ('Country', 'CountryExpand')}


class VatCodeItemExpand(ExpandableEntity):
    _children = {'vat_code': ('VatCode', 'VatCodeExpand')}


class VatRateExpand(ExpandableEntity):
    _children = {'country': ('Country', 'CountryExpand')}


class VatReverseChargeCodeExpand(ExpandableEntity):
    _children = {}


__all__ = ['BankAccountExpand', 'BankExpand', 'BankStatementExpand', 'CashVoucherExpand', 'ConstantSymbolExpand', 'ContactExpand', 'CountryExpand', 'CreditNoteExpand', 'CurrencyExpand', 'ExchangeRateExpand', 'IssuedDocumentPaymentExpand', 'IssuedDocumentTemplateExpand', 'IssuedInvoiceExpand', 'IssuedInvoiceItemExpand', 'IssuedTaxDocumentExpand', 'NumericSequenceExpand', 'PaymentOptionExpand', 'PriceListItemExpand', 'ProformaInvoiceExpand', 'ProformaInvoiceItemExpand', 'ReceivedDocumentPaymentExpand', 'ReceivedInvoiceExpand', 'ReceivedInvoiceItemExpand', 'ReceivedReceiptExpand', 'RegisteredSaleExpand', 'SalesDocumentPaymentForCreditNoteExpand', 'SalesDocumentPaymentForIssuedInvoiceExpand', 'SalesDocumentPaymentForProformaInvoiceExpand', 'SalesOrderExpand', 'SalesOrderItemExpand', 'SalesPosEquipmentExpand', 'SalesReceiptExpand', 'SalesReceiptItemExpand', 'SalesReceiptPaymentExpand', 'StockMovementExpand', 'TagsExpand', 'VatCodeExpand', 'VatCodeItemExpand', 'VatRateExpand', 'VatReverseChargeCodeExpand']
