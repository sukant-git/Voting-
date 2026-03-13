import frappe

def verify():
    frappe.init(site="test1.site", sites_path="../../sites")
    frappe.connect()
    try:
        # Avoid get_doc if it has import issues in the shell
        # Use database queries directly to be safe
        question = frappe.db.get_single_value("Question List", "question")
        is_active = frappe.db.get_single_value("Question List", "is_active")
        print(f"Question from DB: {question}")
        print(f"Is Active from DB: {is_active}")
        
        # Get options from child table
        options = frappe.get_all("Options Table", 
                                 filters={"parent": "Question List", "parenttype": "Question List"}, 
                                 fields=["options"])
        print(f"Options from DB: {[opt.options for opt in options]}")
        
    finally:
        frappe.destroy()

if __name__ == "__main__":
    verify()
