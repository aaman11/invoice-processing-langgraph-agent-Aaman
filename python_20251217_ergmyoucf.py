@app.post("/accept-review-decision")
def accept_review_decision(workflow_id: str, decision: Literal["ACCEPT", "REJECT"]):
    state = load_checkpoint(workflow_id)
    if decision == "ACCEPT":
        resume_from_node("RECONCILE", state)
    else:
        finalize_workflow(state, status="REQUIRES_MANUAL_HANDLING")
    return {"status": "resumed" if decision == "ACCEPT" else "rejected"}