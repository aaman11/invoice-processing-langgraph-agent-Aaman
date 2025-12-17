from typing import TypedDict, List, Optional, Any

class InvoiceState(TypedDict):
    workflow_id: str
    invoice_payload: dict
    extracted_data: Optional[dict]
    vendor_info: Optional[dict]
    po_data: Optional[dict]
    match_score: Optional[float]
    errors: List[str]
    status: str  # e.g., "RUNNING", "PAUSED_FOR_REVIEW", "REQUIRES_MANUAL_HANDLING", "COMPLETED"
    checkpoint_id: Optional[str]