import frappe

def fix():
    # Roles to create
    roles = ["Voter", "Polling Manager"]
    for role_name in roles:
        if not frappe.db.exists("Role", role_name):
            print(f"Creating role {role_name}...")
            frappe.get_doc({
                "doctype": "Role",
                "role_name": role_name
            }).insert()
        else:
            print(f"Role {role_name} already exists.")

    # Aggressive permission reset for Question List
    print("Deleting existing permissions for Question List...")
    frappe.db.delete("Custom DocPerm", {"parent": "Question List"})
    frappe.db.delete("DocPerm", {"parent": "Question List"})
    
    # Force reload from JSON
    frappe.clear_cache(doctype="Question List")
    # Using reload_doc is better for ensuring JSON is parsed correctly
    frappe.reload_doc("vote_polling", "doctype", "question_list", force=True)
    
    meta = frappe.get_meta("Question List")
    print(f"Reloaded Question List meta. Found {len(meta.permissions)} permission entries in meta.")

    if len(meta.permissions) == 0:
        print("Meta permissions still empty! Manually inserting DocPerm...")
        # Since migrate failed to sync, let's do it manually
        perms = [
            {"role": "System Manager", "read": 1, "write": 1, "email": 1, "print": 1, "share": 1},
            {"role": "Polling Manager", "read": 1, "write": 1},
            {"role": "Voter", "read": 1}
        ]
        for p in perms:
            p.update({"doctype": "DocPerm", "parent": "Question List", "parenttype": "DocType", "parentfield": "permissions"})
            frappe.get_doc(p).insert(ignore_permissions=True)
        print("Manual injection completed.")

    # Aggressive permission reset for Create Voting
    print("Deleting existing permissions for Create Voting...")
    frappe.db.delete("Custom DocPerm", {"parent": "Create Voting"})
    frappe.db.delete("DocPerm", {"parent": "Create Voting"})
    
    print("Manually inserting DocPerm for Create Voting with if_owner restriction...")
    cv_perms = [
        {"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1, "submit": 1, "if_owner": 0},
        {"role": "Polling Manager", "read": 1, "create": 1, "if_owner": 1},
        {"role": "Voter", "read": 1, "write": 1, "create": 1, "submit": 1, "if_owner": 1}
    ]
    for p in cv_perms:
        p.update({"doctype": "DocPerm", "parent": "Create Voting", "parenttype": "DocType", "parentfield": "permissions"})
        frappe.get_doc(p).insert(ignore_permissions=True)
    
    frappe.clear_cache(doctype="Create Voting")
    print("Create Voting permission injection completed.")

    admin = frappe.get_doc("User", "Administrator")
    admin_roles = [r.role for r in admin.roles]
    changed = False
    
    if "System Manager" not in admin_roles:
        print("Adding System Manager role to Administrator...")
        admin.add_roles("System Manager")
        changed = True
    
    if "Voter" not in admin_roles:
        print("Adding Voter role to Administrator...")
        admin.add_roles("Voter")
        changed = True
    
    if "Polling Manager" not in admin_roles:
        print("Adding Polling Manager role to Administrator...")
        admin.add_roles("Polling Manager")
        changed = True

    if changed:
        admin.save()
    
    frappe.db.commit()
    print("Optimization/Fixes completed.")

if __name__ == "__main__":
    fix()
