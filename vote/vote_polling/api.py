import frappe


@frappe.whitelist(allow_guest=False)
def get_options_for_question(question=None):
    doc = frappe.get_doc("Question List")
    if not doc.is_active:
        return []
    return [opt.options for opt in doc.options_t]


@frappe.whitelist(allow_guest=False)
def get_data_from_voting_report(question=None):

    pr_name = frappe.db.get_value(
        "Polling Result", {"question": question}, "name")

    if pr_name:
        doc = frappe.get_doc("Polling Result", pr_name)
    else:
        doc = frappe.get_doc({
            "doctype": "Polling Result",
            "question": question
        })
        doc.insert()

    polling_res = frappe.db.sql("""
			SELECT selected_option, COUNT(*) as vote_count
			FROM `tabVoting Report`
			WHERE question = %s
			GROUP BY selected_option
			ORDER BY vote_count DESC
		""", (question), as_dict=True)

    doc.set("results", [])

    for r in polling_res:
        doc.append("results", {
            "option": r["selected_option"],
            "votes": r["vote_count"]
        })

    doc.save()
    return doc
