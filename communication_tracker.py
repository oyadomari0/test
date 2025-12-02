import argparse
import csv
import os

CSV_FILE = 'communications.csv'
CSV_HEADER = ['date', 'counterpart', 'summary', 'action', 'status', 'project_name']

def add_communication(date, counterpart, summary, action, status, project_name):
    """Adds a new communication entry to the CSV file."""
    write_header = not os.path.exists(CSV_FILE) or os.path.getsize(CSV_FILE) == 0

    with open(CSV_FILE, 'a', newline='') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=CSV_HEADER)
        if write_header:
            writer.writeheader()
        writer.writerow({
            'date': date,
            'counterpart': counterpart,
            'summary': summary,
            'action': action,
            'status': status,
            'project_name': project_name
        })
    print("Communication added successfully.")

def _read_communications():
    """Helper function to read and parse the CSV file."""
    try:
        with open(CSV_FILE, 'r') as csvfile:
            reader = csv.DictReader(csvfile)
            return list(reader)
    except FileNotFoundError:
        return None
    except Exception as e:
        print(f"Error reading CSV file: {e}")
        return []

def display_timeline():
    """Displays the timeline of all communications, grouped by project."""
    communications_list = _read_communications()
    if communications_list is None:
        print("No communications recorded yet. Use the 'add' command to begin.")
        return

    if not communications_list:
        print("No communications found.")
        return

    communications_by_project = {}
    for comm in communications_list:
        project_name = comm.get('project_name', 'Unknown Project')
        if project_name not in communications_by_project:
            communications_by_project[project_name] = []
        communications_by_project[project_name].append(comm)

    for project_name, entries in communications_by_project.items():
        print(f"--- Project: {project_name} ---")
        for entry in entries:
            print(f"  Date: {entry.get('date')}, Counterpart: {entry.get('counterpart')}, Summary: {entry.get('summary')}, Action: {entry.get('action')}, Status: {entry.get('status')}")

def search(keyword):
    """Searches for a keyword in the summary, action, and counterpart fields."""
    communications_list = _read_communications()
    if communications_list is None:
        print("No communications recorded yet. Use the 'add' command to begin.")
        return

    found = False
    for comm in communications_list:
        if keyword.lower() in (comm.get('counterpart') or '').lower() or \
           keyword.lower() in (comm.get('summary') or '').lower() or \
           keyword.lower() in (comm.get('action') or '').lower():
            print(f"Date: {comm.get('date')}, Counterpart: {comm.get('counterpart')}, Summary: {comm.get('summary')}, Action: {comm.get('action')}, Status: {comm.get('status')}, Project: {comm.get('project_name')}")
            found = True
    if not found:
        print(f"No entries found with keyword: {keyword}")

def filter_entries(counterpart=None, status=None):
    """Filters entries by counterpart and/or status."""
    communications_list = _read_communications()
    if communications_list is None:
        print("No communications recorded yet. Use the 'add' command to begin.")
        return

    found = False
    for comm in communications_list:
        counterpart_match = counterpart is None or counterpart.lower() == (comm.get('counterpart') or '').lower()
        status_match = status is None or status.lower() == (comm.get('status') or '').lower()

        if counterpart_match and status_match:
            print(f"Date: {comm.get('date')}, Counterpart: {comm.get('counterpart')}, Summary: {comm.get('summary')}, Action: {comm.get('action')}, Status: {comm.get('status')}, Project: {comm.get('project_name')}")
            found = True
    if not found:
        print("No entries found matching the filter criteria.")

def main():
    parser = argparse.ArgumentParser(description="A command-line tool to track communications.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Add command
    add_parser = subparsers.add_parser("add", help="Add a new communication entry.")
    add_parser.add_argument("date", help="Date of the communication.")
    add_parser.add_argument("counterpart", help="The person or organization communicated with.")
    add_parser.add_argument("summary", help="A brief summary of the communication.")
    add_parser.add_argument("action", help="The action taken or to be taken.")
    add_parser.add_argument("status", help="The current status of the communication (e.g., open, closed).")
    add_parser.add_argument("project_name", help="The name of the project this communication is related to.")

    # Timeline command
    subparsers.add_parser("timeline", help="Display the timeline of all communications.")

    # Search command
    search_parser = subparsers.add_parser("search", help="Search for a keyword.")
    search_parser.add_argument("keyword", help="The keyword to search for.")

    # Filter command
    filter_parser = subparsers.add_parser("filter", help="Filter entries by counterpart and/or status.")
    filter_parser.add_argument("--counterpart", help="The counterpart to filter by.")
    filter_parser.add_argument("--status", help="The status to filter by.")

    args = parser.parse_args()

    if args.command == "add":
        add_communication(args.date, args.counterpart, args.summary, args.action, args.status, args.project_name)
    elif args.command == "timeline":
        display_timeline()
    elif args.command == "search":
        search(args.keyword)
    elif args.command == "filter":
        filter_entries(args.counterpart, args.status)

if __name__ == "__main__":
    main()
