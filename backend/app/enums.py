import enum


class MarketType(str, enum.Enum):
    STAMPISTA = "STAMPISTA"
    PRODUZIONE_SERIE = "PRODUZIONE_SERIE"
    LAMIERA = "LAMIERA"
    OTHER = "OTHER"


class DependencyRuleType(str, enum.Enum):
    REQUIRES = "REQUIRES"
    RECOMMENDS = "RECOMMENDS"
    EXCLUDES = "EXCLUDES"


class OfferStatus(str, enum.Enum):
    DRAFT = "DRAFT"
    PENDING_APPROVAL = "PENDING_APPROVAL"
    CONFIRMED = "CONFIRMED"


class OrderStatus(str, enum.Enum):
    CONFIRMED = "CONFIRMED"
    PDF_GENERATED = "PDF_GENERATED"
    NOTIFIED = "NOTIFIED"
