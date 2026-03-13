import frappe

def add_is_active_field():
    if not frappe.db.exists("Custom Field", {"dt": "Question", "fieldname": "is_active"}):
        custom_field = frappe.get_doc({
            "doctype": "Custom Field",
            "dt": "Question",
            "fieldname": "is_active",
            "label": "Is Active",
            "fieldtype": "Check",
            "insert_after": "ending_time",
            "default": "0"
        })
        custom_field.insert()
        frappe.db.commit()
        print("Successfully added is_active field to Question DocType")
    else:
        print("is_active field already exists")
