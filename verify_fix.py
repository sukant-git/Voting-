import frappe

def verify_fix():
    frappe.init(site="test1.site", sites_path="../../sites")
    frappe.connect()
    try:
        print("--- Testing API Fetch ---")
        from vote.vote_polling.api import get_options_for_question
        
        # Mock Question List data for testing
        ql = frappe.get_doc("Question List")
        ql.is_active = 1
        ql.question = "Test Question"
        ql.save()
        
        # Add options
        ql.set("options_t", [
            {"options": "Option A"},
            {"options": "Option B"}
        ])
        ql.save()
        
        options = get_options_for_question()
        print(f"Fetched options: {options}")
        
        print("\n--- Testing Vote Submission ---")
        user = "sukant3011@gmail.com"
        frappe.set_user(user)
        
        # Create a vote
        vote = frappe.get_doc({
            "doctype": "Create Voting",
            "question": "Test Question",
            "options": "Option A"
        })
        
        # This should succeed and create a Voting Report entry
        vote.submit()
        print("Vote submitted successfully")
        
        report = frappe.db.get_value("Voting Report", {"voter": user, "question": "Test Question"}, "selected_option")
        print(f"Report entry found: {report}")
        
        # Attempt to double vote
        print("\n--- Testing Double Vote Prevention ---")
        vote2 = frappe.get_doc({
            "doctype": "Create Voting",
            "question": "Test Question",
            "options": "Option B"
        })
        try:
            vote2.submit()
            print("ERROR: Double vote was allowed!")
        except frappe.ValidationError as e:
            print(f"Success: Double vote prevented: {e}")

    finally:
        frappe.destroy()

if __name__ == "__main__":
    verify_fix()
