import frappe

def test_permission():
    frappe.init(site="test1.site", sites_path="../../sites")
    frappe.connect()
    try:
        user = "sukant3011@gmail.com"
        frappe.set_user(user)
        print(f"Testing as user: {user}")
        
        # Exact filters from client-side code
        filters = {"is_active": 1, "docstatus": 1}
        val = frappe.db.get_value("Question", filters, "name")
        print(f"Result for Question with filters {filters}: {val}")
        
        if not val:
            # Check if record exists without filters
            all_questions = frappe.db.get_list("Question", fields=["name", "is_active", "docstatus", "owner"])
            print(f"All questions: {all_questions}")
            
            # Check if user has permission
            has_perm = frappe.has_permission("Question", "read", user=user)
            print(f"Has read permission on Question: {has_perm}")
            
    finally:
        frappe.destroy()

if __name__ == "__main__":
    test_permission()
