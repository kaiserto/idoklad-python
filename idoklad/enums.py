"""Enumy iDoklad API – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

from enum import IntEnum


class AccessPointType(IntEnum):
    SeyforSk = 1


class AccountingType(IntEnum):
    Unspecified = 0
    FixedExpenses = 1
    ActualExpenses = 2
    SingleEntry = 3
    DoubleEntry = 4


class AgendaDeleteStatus(IntEnum):
    None_ = 0
    RequestSent = 1
    RequestConfirmed = 2


class AgreementStatus(IntEnum):
    Agreed = 1


class AgreementType(IntEnum):
    GdprCookies = 0
    GdprMarketing = 1
    Ai = 2


class ApiPeppolValidationStage(IntEnum):
    Unknown = 0
    Schematron = 1
    Xsd = 2
    Xml = 3


class ApiPurchasesPaymentDocumentType(IntEnum):
    CashVoucher = 2
    BankStatement = 4


class ApiSalesPaymentDocumentType(IntEnum):
    CashVoucher = 2
    BankStatement = 4


class ApiSalesPaymentForDocumentType(IntEnum):
    IssuedInvoice = 0
    ProformaInvoice = 1
    CreditNote = 3
    SalesReceipt = 6
    IssuedDebitNote = 12


class AttachmentDocumentType(IntEnum):
    IssuedInvoice = 0
    ProformaInvoice = 1
    CreditNote = 3
    ReceivedInvoice = 5
    SalesOrder = 7
    ReceivedReceipt = 11
    IssuedDebitNote = 12
    ReceivedCreditNote = 13
    ReceivedDebitNote = 14
    ReceivedTaxDocument = 15
    ReceivedProformaInvoice = 16


class AttachmentStorageType(IntEnum):
    None_ = 0
    Doklad = 1
    Inbox = 2


class AuthenticationErrorCode(IntEnum):
    FreeSubscription = 0
    NeedToDowngrade = 1
    Expired = 2


class BankMailHistoryStatus(IntEnum):
    Unprocessed = 0
    Success = 1
    NoBankAccount = 2
    BadMessage = 3
    CurrencyCodeNotMatched = 4
    NoSuitableParser = 5
    NotMessageForSelectedParser = 6
    NotOwnKbBankAccount = 7
    BothOwnKbBankAccounts = 8
    UnspecifiedError = 9
    InvalidAccountNumber = 10
    ZeroItemAmount = 11
    InvalidIban = 12
    VariableSymbolTooLong = 13


class BankStatementPairingStatus(IntEnum):
    Unpaired = 0
    Paired = 1
    UnpairedDidntFindInvoice = 2
    UnpairedFoundManyVariableSymbol = 3
    PairedWithReceipt = 4


class BatchResultType(IntEnum):
    Success = 0
    PartialSuccess = 1
    Failure = 2


class CashVoucherDependencyStatus(IntEnum):
    Unpaired = 0
    PairedWithInvoice = 1
    PairedWithReceipt = 2
    IsSummarySalesReceipt = 3


class CorrectedDocumentType(IntEnum):
    CreditNote = 3
    IssuedDebitNote = 12


class DiscountType(IntEnum):
    None_ = 0
    Grouped = 1
    Individual = 2
    OnDocument = 3


class DocumentPaymentPurchaseType(IntEnum):
    All = 0
    ReceivedInvoice = 1
    ReceivedReceipt = 2
    ReceivedCreditNote = 3
    ReceivedProformaInvoice = 4


class DocumentPaymentSalesType(IntEnum):
    All = 0
    IssuedInvoice = 1
    ProformaInvoice = 2
    CreditNote = 3
    SalesReceipt = 4


class DocumentType(IntEnum):
    IssuedInvoice = 0
    ProformaInvoice = 1
    CashVoucher = 2
    CreditNote = 3
    BankStatement = 4
    ReceivedInvoice = 5
    SalesReceipt = 6
    SalesOrder = 7
    RecurringInvoice = 8
    InternalDocument = 9
    IssuedTaxDocument = 10
    ReceivedReceipt = 11
    IssuedDebitNote = 12
    ReceivedCreditNote = 13
    ReceivedDebitNote = 14
    ReceivedTaxDocument = 15
    ReceivedProformaInvoice = 16
    RegisteredSale = 101
    IssuedDocumentTemplate = 102


class DokladErrorCode(IntEnum):
    None_ = 0
    System = 500
    BadFormat = 400
    RequestTooLarge = 413
    UserRights = 420
    Billing = 600
    InvoiceDependency = 101
    CashVoucherDependency = 102
    BankStatementItemDependency = 103
    AccountedProformaDependency = 104
    CreditNotesDependency = 105
    PaymentsDependency = 106
    Export = 107
    Imported = 108
    IsRegistered = 109
    AlreadyPaid = 110
    OffsetNotPossible = 111
    AlreadyAccounted = 112
    NotPaid = 113
    RecurringInvoicesDependency = 114
    IssuedDocumentTemplateDependency = 115
    SendMailFailed = 116
    SalesPosEquipmentDependency = 117
    InvalidIdentificationNumberFormat = 118
    OssRegime = 119
    MaxAttachmentsCount = 120
    ReferralInvoice = 121
    MailThreshold = 122
    NumericSequenceUniqueness = 123
    RegistrationExceeded = 124
    RegistrationForbidden = 125
    ApiForbidden = 126
    VatRateType = 127
    UpdateProformaAlreadyAccounted = 128
    UpdateProformaAlreadyPaid = 129
    UpdateProformaHasTaxDocuments = 130
    DeleteProformaAlreadyAccounted = 131
    DeleteProformaHasTaxDocuments = 132
    PostProformaAlreadyAccounted = 133
    PutProformaAlreadyAccounted = 134
    PutProformaHasTaxDocuments = 135
    UpdateCashVoucherFromSalesReceipt = 136
    PairRestricted_ProformaAlreadyAccounted = 137
    PairRestricted_ProformaHasTaxDocuments = 138
    PairRestricted_DocumentIsPaid = 139
    PairRestricted_DocumentIsDeleted = 140
    PairRestricted_DocumentHasDifferentCurrency = 141
    UpdateRestrictedNotAllowedProperties = 142
    NoCashRegisterFoundForCurrency = 143
    NoBankAccountFoundForCurrency = 144
    PairRestrictedDocumentIsPaired = 145
    PairRestrictedTotalDoesNotMatch = 146
    PairRestrictedNotExactlyOneItem = 147
    CustomVatRestriction = 148
    UpdateRestrictedReducedItems = 149
    UnsupportedVatRateWithPositiveSum = 150
    ConflictVatRateAndDate = 151
    AgendaChangeOwner_InsufficientSubscription = 152
    AgendaChangeOwner_UserNotInAgenda = 153
    AgendaChangeOwner_UserNotVerified = 154
    AccountantNotSpecified = 155
    Inbox_NotRegistered = 156
    Inbox_AlreadyEnabled = 157
    Inbox_Disabled = 158
    Inbox_BasicMiningNotCompletedYet = 159
    Inbox_UnsupportedAttachmentFormat = 160
    Inbox_AttachmentAlreadyProcessedToDocument = 161
    Inbox_AttachmentNotProcessedToDocument = 162
    Inbox_AttachmentAiProcessed = 163
    Inbox_NoCredit = 164
    SalesOrder_ExpiredStateNotAllowed = 166
    Invalid_Password = 169
    EInvoice_DocumentSentToPeppol = 170
    EInvoice_Invalid = 171
    EInvoice_ReceivingAlreadyConfigured = 172
    EInvoice_SendingAlreadyConfigured = 173
    EInvoice_ReceivingConfiguredForAnotherCompany = 174
    EInvoice_ConnectionFailed = 175
    EInvoice_Unauthorized = 176
    EInvoice_InvalidScope = 177
    EInvoice_Forbidden = 178
    EInvoice_AccountLocked = 179
    EInvoice_ReceivingConfiguredWithSameClientId = 180
    EInvoice_VatIdentificationNumberSkChangeBlocked = 181
    EInvoice_CredentialsVatMismatch = 182
    EInvoice_ReceivedViaPeppolReadOnly = 183
    EInvoice_NotEInvoice = 184
    EInvoice_SendingNotConfigured = 185
    CorrectiveDocumentDependency = 186
    AttachmentReadOnly = 187
    UnsupportedDocumentType = 188


class DurationType(IntEnum):
    Default = 0
    Month = 1
    Quarter = 3
    Year = 12
    CzTrial = 99


class EInvoiceChannel(IntEnum):
    None_ = 0
    XmlDownloaded = 1
    XmlSentViaMail = 2
    XmlSentViaPeppol = 3


class EInvoiceDeliveryMode(IntEnum):
    DigitalPostman = 0
    Email = 1


class EInvoiceSendMethod(IntEnum):
    Attachment = 0
    Link = 1


class EInvoiceState(IntEnum):
    NotApplicable = 0
    PendingSend = 1
    Overdue = 2
    XmlDownloaded = 10
    EmailSent = 21
    EmailViewed = 23
    SentToPeppol = 31
    PeppolErrorOrPendingRetry = 32
    DeliveredToPeppol = 33


class EInvoiceStatus(IntEnum):
    Default = 0
    Accepted = 1
    Sent = 2
    ReceiveConfirmed = 3
    Delivered = 4
    Failed = 5
    ReceiverNotFound = 6


class EetMode(IntEnum):
    Never = 0
    RatherNot = 1
    RatherYes = 2
    Always = 3


class EetRegime(IntEnum):
    None_ = 0
    Ordinary = 1
    Simplified = 2


class EetResponsibility(IntEnum):
    Idoklad = 0
    ExternalApplication = 1


class EetStatus(IntEnum):
    None_ = 0
    NotRegistered = 1
    Registered = 2
    Canceled = -1


class ElectronicRecordsOfSalesStatus(IntEnum):
    NotRegistered = 1
    Registered = 2


class ExportableEntityType(IntEnum):
    CashVoucher = 0
    Contact = 1
    CreditNote = 2
    IssuedInvoice = 3
    IssuedInvoicePayment = 4
    ReceivedInvoicePayment = 5
    ProformaInvoice = 6
    ReceivedInvoice = 7
    SalesReceipt = 8
    PriceListItem = 10
    IssuedTaxDocument = 11


class ExportedState(IntEnum):
    NotExported = 0
    Exported = 1
    Changed = 2
    Deleted = 3


class IdentificationValidationResult(IntEnum):
    Ok = 0
    NoValue = 1
    BadFormat = 2
    CheckFailed = 3
    OtherError = 4


class ImportedState(IntEnum):
    NotImported = 0
    Imported = 1


class InboxAttachmentAiReviewStatus(IntEnum):
    NotReviewedByAi = 0
    InProgress = 1
    Completed = 2


class InboxAttachmentDocumentType(IntEnum):
    ReceivedInvoice = 5
    ReceivedReceipt = 11
    ReceivedCreditNote = 13
    ReceivedDebitNote = 14
    ReceivedTaxDocument = 15
    ReceivedProformaInvoice = 16


class InboxAttachmentStatus(IntEnum):
    InSeyforInboxProcessing = 0
    ProcessedInInbox = 1
    ProcessedToDocument = 2


class InboxAttachmentType(IntEnum):
    None_ = 0
    ReceivedInvoice = 5
    ReceivedReceipt = 11
    ReceivedInvoiceAttachment = 50
    ReceivedReceiptAttachment = 110
    ReceivedCreditNote = 13
    ReceivedCreditNoteAttachment = 130
    ReceivedDebitNote = 14
    ReceivedDebitNoteAttachment = 140
    ReceivedTaxDocument = 15
    ReceivedTaxDocumentAttachment = 150
    ReceivedProformaInvoice = 16
    ReceivedProformaInvoiceAttachment = 160


class InboxRequestType(IntEnum):
    InboxEmail = 0
    Api = 1


class InvoiceReportDocumentType(IntEnum):
    IssuedInvoice = 0
    ProformaInvoice = 1


class InvoiceType(IntEnum):
    None_ = -1
    Issued = 0
    Received = 1


class IssuedDocumentTemplateItemGetType(IntEnum):
    ItemTypeNormal = 0
    ItemTypeRound = 1
    ItemTypeReduce = 2


class IssuedDocumentTemplateType(IntEnum):
    IssuedInvoice = 0
    ProformaInvoice = 1
    SalesOrder = 7


class IssuedInvoiceItemType(IntEnum):
    ItemTypeNormal = 0
    ItemTypeRound = 1
    ItemTypeReduce = 2
    ItemTypeDiscount = 3


class Language(IntEnum):
    Cz = 1
    Sk = 2
    En = 3
    De = 4


class LegislationType(IntEnum):
    Sk = 1
    Cz = 2


class LicenceStatus(IntEnum):
    Ok = 1
    Changed = 2
    WillExpireSoon = 3
    NeedToDowngrade = 4
    Expired = 5


class LogActionType(IntEnum):
    Insert = 1
    Update = 2
    Delete = 3
    PaymentCreated = 4
    PaymentDeleted = 5
    DocumentPrinted = 6
    DocumentExportedToPdf = 7
    SentEmail = 8
    PaymentConfirmation = 9
    ReminderSent = 10
    ExportToAccountingSoftware = 11
    CancelExportedState = 12
    ImportedFromSalesPosEquipment = 13
    SalesReceiptAccounting = 15
    SalesReceiptAccountingCanceled = 16
    UnmarkAsDeleted = 17
    DeliveryNotePrinted = 18
    TaxReceiptForPaymentPrinted = 19


class LogEntityType(IntEnum):
    IssuedInvoice = 0
    ProformaInvoice = 1
    CashVoucher = 2
    CreditNote = 3
    BankStatement = 4
    ReceivedInvoice = 5
    SalesReceipt = 6
    SalesOrder = 7
    RecurringInvoice = 8
    InternalDocument = 9
    Contact = 10
    Agenda = 11
    User = 12
    Tag = 13
    SalesOffice = 14
    SalesPosEquipment = 15
    PriceListItem = 16
    IssuedDocumentTemplate = 102
    EetCertificate = 17
    BankAccount = 18
    CashRegister = 19
    VatControlStatement = 20
    VatReturn = 21
    VatSummaryReportVies = 22
    IncomeTax = 23
    NumericSequence = 24


class MailSentType(IntEnum):
    NotSent = 0
    Sent = 1
    SentAndRead = 2


class MiningSourceState(IntEnum):
    None_ = 0
    InProgress = 1
    WaitingApproval = 2
    Approved = 3
    Done = 4
    Failed = 5


class MiningSourceType(IntEnum):
    Isdoc = 0
    ZugferdOrFacturX = 1
    Rossum = 2
    QrInvoice = 3
    QrInvoiceSk = 4
    InvoiceBySquare = 5
    PayBySquare = 6
    InvoiceItemsBySquare = 7
    QrCodePayment = 8
    Gpt = 9
    Peppol = 10


class MobileStoreType(IntEnum):
    None_ = 0
    GooglePlay = 1
    AppStore = 2


class MovementType(IntEnum):
    Entry = 1
    Issue = -1


class NotificationSeverityType(IntEnum):
    Important = 1
    Warning = 2
    Normal = 3
    General = 4


class NotificationType(IntEnum):
    Support = 0
    BankStatement = 1
    DocumentLinkActivated = 3
    RemindersDisabled = 4
    VatPayerLimitReached = 5
    ApiLimit = 7
    RecurringInvoice = 9
    RemindedInvoice = 10
    NewsInApplication = 11
    OfflinePayment = 12
    ReferralExpiredSoon = 13
    ReferralPromoCodeExpiredSoon = 14
    ReferralPointsManual = 15
    RecurringOrder = 16
    EetCertificate = 17
    EetUnregisteredSales = 18
    CustomMessage = 19
    ProformaPaymentNotAccounted = 20
    DocumentNumberExceeded = 21
    InboxMailAttachmentCreated = 22
    ExpiredTransactions = 23
    SalesOrderNewComment = 24


class NotificationUserStatus(IntEnum):
    New = 0
    Unread = 1
    Read = 2


class NumericSequenceDocumentType(IntEnum):
    IssuedInvoice = 0
    ProformaInvoice = 1
    CashVoucher = 2
    CreditNote = 3
    BankStatement = 4
    ReceivedInvoice = 5
    SalesReceipt = 6
    SalesOrder = 7
    InternalDocument = 9
    IssuedTaxDocument = 10
    ReceivedReceipt = 11


class OrderType(IntEnum):
    Normal = 0
    Recurring = 1
    Automatic = 2


class PairedDocumentType(IntEnum):
    IssuedInvoice = 0
    ProformaInvoice = 1
    CreditNote = 3
    ReceivedInvoice = 5
    ReceivedReceipt = 11
    IssuedDebitNote = 12
    ReceivedCreditNote = 13
    ReceivedDebitNote = 14
    ReceivedProformaInvoice = 16


class PairingDocumentType(IntEnum):
    CashVoucher = 2
    BankStatement = 4


class PairingStatus(IntEnum):
    Unpaired = 0
    Paired = 1


class PaymentMethodType(IntEnum):
    GoPay = 0
    Proforma = 1


class PaymentOption(IntEnum):
    WithoutPayment = 0
    WithPayment = 1
    WithOnlyEetPayment = 2


class PaymentStatus(IntEnum):
    Unpaid = 0
    Paid = 1
    PartialPaid = 2
    Overpaid = 3


class PeppolDocumentType(IntEnum):
    IssuedInvoice = 0
    CreditNote = 3
    IssuedDebitNote = 12
    IssuedTaxDocument = 10


class PeriodType(IntEnum):
    Month = 1
    Quarter = 3
    Year = 12


class PostIssuedInvoiceItemType(IntEnum):
    ItemTypeNormal = 0
    ItemTypeReduce = 2


class PriceType(IntEnum):
    WithVat = 0
    WithoutVat = 1
    OnlyBase = 2


class PriceTypeWithoutOnlyBase(IntEnum):
    WithVat = 0
    WithoutVat = 1


class ProformaInvoiceItemType(IntEnum):
    ItemTypeNormal = 0
    ItemTypeRound = 1


class PurchasePaymentForDocumentType(IntEnum):
    ReceivedInvoice = 5
    ReceivedReceipt = 11
    ReceivedCreditNote = 13
    ReceivedDebitNote = 14
    ReceivedProformaInvoice = 16


class ReceivedDocumentPaymentDocumentType(IntEnum):
    ReceivedInvoice = 5
    ReceivedCreditNote = 13
    ReceivedDebitNote = 14
    ReceivedProformaInvoice = 16


class ReceivedDocumentType(IntEnum):
    ReceivedInvoice = 5
    ReceivedCreditNote = 13
    ReceivedDebitNote = 14
    ReceivedTaxDocument = 15
    ReceivedProformaInvoice = 16


class ReceivedReceiptDependencyStatus(IntEnum):
    Unpaired = 0
    Paired = 1


class RecurrenceType(IntEnum):
    Days = 0
    Weeks = 1
    Months = 2
    Years = 3


class RecurrenceTypeOfEnd(IntEnum):
    Never = 0
    OnSpecificDate = 1
    AfterNumberCreated = 2


class RecurringDocumentType(IntEnum):
    IssuedInvoice = 0
    ProformaInvoice = 1


class RecurringEInvoiceChannel(IntEnum):
    None_ = 0
    XmlSentViaMail = 1
    XmlSentViaPeppol = 2


class RecurringInvoiceDeliveryResult(IntEnum):
    None_ = 0
    PeppolSent = 1
    PeppolFailed = -1
    EmailSent = 2
    EmailFailed = -2


class RecurringInvoiceItemGetType(IntEnum):
    ItemTypeNormal = 0
    ItemTypeRound = 1
    ItemTypeReduce = 2


class RecurringInvoiceItemPostType(IntEnum):
    ItemTypeNormal = 0
    ItemTypeRound = 1


class RecurringPaymentState(IntEnum):
    RecurringPaymentDeactivated = 12
    RecurringPaymentExpiredCard = 13


class RegisteredSaleState(IntEnum):
    New = 0
    Registered = 1
    Error = -1
    EetTimeoutError = -2
    CertificateError = -3
    ValidationError = -4
    UnknownError = -5


class RegisteredSaleStatus(IntEnum):
    New = 0
    Registered = 1
    EetError = -1
    EetTimeoutError = -2
    CertificateError = -3
    ValidationError = -4
    UnknownError = -5


class RegisteredSaleType(IntEnum):
    CashVoucher = 0
    Payment = 1
    SalesReceipt = 2


class RemindersDocumentType(IntEnum):
    IssuedInvoice = 0
    ProformaInvoice = 1


class ReportDocumentType(IntEnum):
    IssuedInvoice = 0
    ProformaInvoice = 1
    CreditNote = 2
    SalesReceipt = 3
    ReceivedInvoice = 4
    CashVoucher = 5
    BankStatement = 6
    SalesOrder = 7
    IssuedTaxDocument = 8


class RequestCompanyInfoChangeResult(IntEnum):
    Changed = 0
    RequestSentToEmail = 1


class ReverseChargeType(IntEnum):
    NoReverseCharge = 0
    ReverseCharge = 1
    Mixed = 2


class Round(IntEnum):
    Never = 0
    Always = 1
    ByPaymentOption = 2


class SalesOrderItemType(IntEnum):
    ItemTypeNormal = 0
    ItemTypeRound = 1


class SalesOrderState(IntEnum):
    Created = 0
    Offered = 1
    Ordered = 2
    Invoiced = 3
    Rejected = 4
    Expired = 5


class SalesPosEquipmentType(IntEnum):
    CashRegister = 0
    External = 1


class SalesReceiptItemType(IntEnum):
    ItemTypeNormal = 0
    ItemTypeRound = 1


class SendType(IntEnum):
    AsPdf = 0
    AsLink = 1


class SubscriptionType(IntEnum):
    Free = 0
    Basic = 1
    Standard = 2
    Premium = 3


class TaxSubjectType(IntEnum):
    Person = 0
    Company = 1


class TaxingType(IntEnum):
    DayOfIssue = 0
    LastDayOfMonth = 1


class ThreadItemType(IntEnum):
    Question = 0
    Info = 1
    Result = 2


class UserRight(IntEnum):
    Admin = 0
    User = 1
    NoRights = 2


class ValidationType(IntEnum):
    Required = 1
    DataType = 2
    StringLength = 3
    Range = 4
    RegularExpression = 5
    CannotEqual = 6
    CollectionRange = 7
    Color = 8
    DateGreaterOrEqualThan = 9
    DateTime = 10
    DecimalGreaterThanZero = 11
    EmailAddress = 12
    EmailCollection = 13
    MinCollectionLength = 14
    NotEmptyString = 15
    NullableForeignKey = 16
    RequiredIf = 17
    RequiredIfHasValue = 18
    RequiredNonDefault = 19
    IdentificationNumber = 20
    NumericSequenceNumberFormat = 21
    BankAccountNumber = 22
    Iban = 23
    MinPasswordStrength = 24
    DateGreaterOrEqualThanAnotherDate = 25
    MinValue = 26
    CopyCountEndOnRecurringInvoice = 27
    DateOfEndOnRecurringInvoice = 28
    DateGreaterOrEqualThanToday = 29
    IssueLastDayOfMonthOnRecurringInvoice = 30
    LogoAndSignatureExtension = 31
    CannotEqualIf = 32
    NullOrEmptyStringIf = 33
    NullIf = 34
    DecimalZeroOrDefaultIf = 35
    DateTimeInUtc = 36
    VatIdentificationNumber = 37
    VatIdentificationNumberSk = 38


class VatCodeFilterPartner(IntEnum):
    WithoutRestriction = 0
    Domestic = 1
    EuMember = 2
    ThirdCountry = 3


class VatMovementType(IntEnum):
    None_ = 0
    Entry = 1
    Issue = -1


class VatOnPayStatus(IntEnum):
    Disabled = 0
    Enabled = 1
    InvoiceNeedsTaxing = 2


class VatPayerNotificationLimitType(IntEnum):
    Lower = 0
    Upper = 1


class VatPeriod(IntEnum):
    Month = 1
    Quarter = 3


class VatRateType(IntEnum):
    Reduced1 = 0
    Basic = 1
    Zero = 2
    Reduced2 = 3


class VatRegime(IntEnum):
    NonVatRegime = 0
    VatRegime = 1


class VatRegistrationType(IntEnum):
    NotVatPayer = 0
    VatPayer = 1
    IdentifiedPersonVat = 2


class WebhookActionType(IntEnum):
    Insert = 1
    Update = 2
    Delete = 3
    PaymentCreated = 4
    PaymentDeleted = 5
    SalesReceiptAccounting = 15
    SalesReceiptAccountingCanceled = 16
    UnmarkAsDeleted = 17


class WebhookEntityType(IntEnum):
    IssuedInvoice = 0
    ProformaInvoice = 1
    CashVoucher = 2
    CreditNote = 3
    BankStatement = 4
    ReceivedInvoice = 5
    SalesReceipt = 6
    SalesOrder = 7
    RecurringInvoice = 8
    InternalDocument = 9
    Contact = 10
    Agenda = 11
    PriceListItem = 16
    IssuedTaxDocument = 25
    ReceivedReceipt = 34


class YearType(IntEnum):
    Actual = 0
    Last = 1


class DebtInterval(IntEnum):
    Days30 = 30
    Days60 = 60
    Days90 = 90
    Over90Days = 999


class FilterOperator(IntEnum):
    Lt = 0
    Lte = 1
    Gt = 2
    Gte = 3
    Eq = 4
    Neq = 5
    Ct = 6
    Nct = 7
    Ss = 8


class FilterType(IntEnum):
    And = 0
    Or = 1


class FilterValueCoding(IntEnum):
    None_ = 0
    Base64 = 1


class SortDirection(IntEnum):
    Asc = 0
    Desc = 1


__all__ = ['AccessPointType', 'AccountingType', 'AgendaDeleteStatus', 'AgreementStatus', 'AgreementType', 'ApiPeppolValidationStage', 'ApiPurchasesPaymentDocumentType', 'ApiSalesPaymentDocumentType', 'ApiSalesPaymentForDocumentType', 'AttachmentDocumentType', 'AttachmentStorageType', 'AuthenticationErrorCode', 'BankMailHistoryStatus', 'BankStatementPairingStatus', 'BatchResultType', 'CashVoucherDependencyStatus', 'CorrectedDocumentType', 'DiscountType', 'DocumentPaymentPurchaseType', 'DocumentPaymentSalesType', 'DocumentType', 'DokladErrorCode', 'DurationType', 'EInvoiceChannel', 'EInvoiceDeliveryMode', 'EInvoiceSendMethod', 'EInvoiceState', 'EInvoiceStatus', 'EetMode', 'EetRegime', 'EetResponsibility', 'EetStatus', 'ElectronicRecordsOfSalesStatus', 'ExportableEntityType', 'ExportedState', 'IdentificationValidationResult', 'ImportedState', 'InboxAttachmentAiReviewStatus', 'InboxAttachmentDocumentType', 'InboxAttachmentStatus', 'InboxAttachmentType', 'InboxRequestType', 'InvoiceReportDocumentType', 'InvoiceType', 'IssuedDocumentTemplateItemGetType', 'IssuedDocumentTemplateType', 'IssuedInvoiceItemType', 'Language', 'LegislationType', 'LicenceStatus', 'LogActionType', 'LogEntityType', 'MailSentType', 'MiningSourceState', 'MiningSourceType', 'MobileStoreType', 'MovementType', 'NotificationSeverityType', 'NotificationType', 'NotificationUserStatus', 'NumericSequenceDocumentType', 'OrderType', 'PairedDocumentType', 'PairingDocumentType', 'PairingStatus', 'PaymentMethodType', 'PaymentOption', 'PaymentStatus', 'PeppolDocumentType', 'PeriodType', 'PostIssuedInvoiceItemType', 'PriceType', 'PriceTypeWithoutOnlyBase', 'ProformaInvoiceItemType', 'PurchasePaymentForDocumentType', 'ReceivedDocumentPaymentDocumentType', 'ReceivedDocumentType', 'ReceivedReceiptDependencyStatus', 'RecurrenceType', 'RecurrenceTypeOfEnd', 'RecurringDocumentType', 'RecurringEInvoiceChannel', 'RecurringInvoiceDeliveryResult', 'RecurringInvoiceItemGetType', 'RecurringInvoiceItemPostType', 'RecurringPaymentState', 'RegisteredSaleState', 'RegisteredSaleStatus', 'RegisteredSaleType', 'RemindersDocumentType', 'ReportDocumentType', 'RequestCompanyInfoChangeResult', 'ReverseChargeType', 'Round', 'SalesOrderItemType', 'SalesOrderState', 'SalesPosEquipmentType', 'SalesReceiptItemType', 'SendType', 'SubscriptionType', 'TaxSubjectType', 'TaxingType', 'ThreadItemType', 'UserRight', 'ValidationType', 'VatCodeFilterPartner', 'VatMovementType', 'VatOnPayStatus', 'VatPayerNotificationLimitType', 'VatPeriod', 'VatRateType', 'VatRegime', 'VatRegistrationType', 'WebhookActionType', 'WebhookEntityType', 'YearType', 'DebtInterval', 'FilterOperator', 'FilterType', 'FilterValueCoding', 'SortDirection']
