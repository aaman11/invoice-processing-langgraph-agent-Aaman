def understand_node(state: InvoiceState) -> InvoiceState:
    # Use Bigtool to pick OCR provider
    ocr_tool = bigtool_select("ocr_provider")
    extracted = ocr_tool.run(state["attachments"])
    parsed = parse_line_items(extracted.text)
    return {**state, "extracted_data": parsed}

def checkpoint_hitl_node(state: InvoiceState) -> InvoiceState:
    if state["match_score"] < 0.8:
        checkpoint_id = db_checkpointer.save(state)
        review_url = f"https://invoice-flow-98bbdc12.base44.app/review/{state['workflow_id']}"
        return {
            **state,
            "status": "PAUSED_FOR_REVIEW",
            "checkpoint_id": checkpoint_id,
            "review_url": review_url
        }
    return state  # skip HITL if match is good