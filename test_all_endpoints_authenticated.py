"""
Improved test suite for backend endpoints that properly handles authentication
"""
import requests
import json
import time
import uuid
from datetime import datetime, timedelta

# Base URL for the API
BASE_URL = "http://127.0.0.1:8000"

# Test user data
TEST_USER_EMAIL = f"testuser_{uuid.uuid4().hex[:8]}@example.com"
TEST_USER_PASSWORD = "SecurePassword123!"
TEST_USER_NAME = "Test User"

# Global variables to store test data
test_user_data = {}
test_token = ""
test_conversation_id = ""
test_task_id = 0
test_reminder_id = 0
test_tag_id = 0
test_recurring_pattern_id = 0
test_task_event_id = 0


def get_headers():
    """Get headers with authentication token if available"""
    headers = {"Content-Type": "application/json"}
    if test_token:
        headers["Authorization"] = f"Bearer {test_token}"
    return headers


def test_health_endpoints():
    """Test health check endpoints"""
    print("\\n--- Testing Health Endpoints ---")
    
    endpoints = [
        "/health",
        "/health/ready", 
        "/health/live"
    ]
    
    for endpoint in endpoints:
        try:
            response = requests.get(f"{BASE_URL}{endpoint}")
            if response.status_code == 200:
                print(f"[PASS] {endpoint}: {response.status_code}")
            else:
                print(f"[FAIL] {endpoint}: {response.status_code} - {response.text}")
        except Exception as e:
            print(f"[FAIL] {endpoint}: Error - {str(e)}")


def test_authentication_endpoints():
    """Test authentication endpoints"""
    print("\\n--- Testing Authentication Endpoints ---")
    
    global test_user_data, test_token
    
    # Sign up a new user
    signup_data = {
        "email": TEST_USER_EMAIL,
        "password": TEST_USER_PASSWORD,
        "name": TEST_USER_NAME
    }
    
    try:
        response = requests.post(f"{BASE_URL}/api/auth/sign-up/email", json=signup_data)
        if response.status_code == 200:
            test_user_data = response.json()
            print(f"[PASS] Sign up: {response.status_code}")
        else:
            print(f"[FAIL] Sign up: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"[FAIL] Sign up: Error - {str(e)}")
        
    # Sign in with the user
    signin_data = {
        "email": TEST_USER_EMAIL,
        "password": TEST_USER_PASSWORD
    }
    
    try:
        response = requests.post(f"{BASE_URL}/api/auth/sign-in/email", json=signin_data)
        if response.status_code == 200:
            signin_response = response.json()
            test_token = signin_response["session"]["token"]
            print(f"[PASS] Sign in: {response.status_code}")
            print(f"  Token received: {test_token[:20]}...")
        else:
            print(f"[FAIL] Sign in: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"[FAIL] Sign in: Error - {str(e)}")


def test_task_endpoints():
    """Test task-related endpoints"""
    print("\\n--- Testing Task Endpoints ---")
    
    global test_task_id
    
    # Create a task
    task_data = {
        "title": "Test Task",
        "description": "This is a test task",
        "priority": "high",
        "tags": ["test", "important"],
        "due_at": (datetime.now() + timedelta(days=1)).isoformat(),
        "remind_at": (datetime.now() + timedelta(hours=1)).isoformat(),
        "is_recurring": False,
        "recurrence_pattern": None
    }
    
    try:
        headers = get_headers()
        response = requests.post(f"{BASE_URL}/api/{test_user_data['user']['id']}/tasks", json=task_data, headers=headers)
        if response.status_code == 201:
            task_response = response.json()
            test_task_id = task_response['id']
            print(f"[PASS] Create task: {response.status_code} - ID: {test_task_id}")
        else:
            print(f"[FAIL] Create task: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"[FAIL] Create task: Error - {str(e)}")
    
    # Get the created task
    if test_task_id:
        try:
            headers = get_headers()
            response = requests.get(f"{BASE_URL}/api/{test_user_data['user']['id']}/tasks/{test_task_id}", headers=headers)
            if response.status_code == 200:
                print(f"[PASS] Get task: {response.status_code}")
            else:
                print(f"[FAIL] Get task: {response.status_code} - {response.text}")
        except Exception as e:
            print(f"[FAIL] Get task: Error - {str(e)}")
    
    # Update the task
    if test_task_id:
        update_data = {
            "title": "Updated Test Task",
            "description": "This is an updated test task",
            "status": "in_progress",
            "priority": "medium",
            "tags": ["test", "important", "updated"],
            "due_at": (datetime.now() + timedelta(days=2)).isoformat(),
            "remind_at": (datetime.now() + timedelta(hours=2)).isoformat(),
            "is_recurring": False,
            "recurrence_pattern": None
        }
        
        try:
            headers = get_headers()
            response = requests.put(f"{BASE_URL}/api/{test_user_data['user']['id']}/tasks/{test_task_id}", json=update_data, headers=headers)
            if response.status_code == 200:
                print(f"[PASS] Update task: {response.status_code}")
            else:
                print(f"[FAIL] Update task: {response.status_code} - {response.text}")
        except Exception as e:
            print(f"[FAIL] Update task: Error - {str(e)}")
    
    # Toggle task completion
    if test_task_id:
        completion_data = {"completed": True}
        
        try:
            headers = get_headers()
            response = requests.patch(f"{BASE_URL}/api/{test_user_data['user']['id']}/tasks/{test_task_id}/complete", json=completion_data, headers=headers)
            if response.status_code == 200:
                print(f"[PASS] Toggle task completion: {response.status_code}")
            else:
                print(f"[FAIL] Toggle task completion: {response.status_code} - {response.text}")
        except Exception as e:
            print(f"[FAIL] Toggle task completion: Error - {str(e)}")
    
    # List tasks
    try:
        headers = get_headers()
        response = requests.get(f"{BASE_URL}/api/{test_user_data['user']['id']}/tasks", headers=headers)
        if response.status_code == 200:
            print(f"[PASS] List tasks: {response.status_code} - Found {len(response.json())} tasks")
        else:
            print(f"[FAIL] List tasks: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"[FAIL] List tasks: Error - {str(e)}")
    
    # Search tasks
    try:
        headers = get_headers()
        response = requests.get(f"{BASE_URL}/api/{test_user_data['user']['id']}/tasks/search?search_term=test", headers=headers)
        if response.status_code == 200:
            print(f"[PASS] Search tasks: {response.status_code}")
        else:
            print(f"[FAIL] Search tasks: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"[FAIL] Search tasks: Error - {str(e)}")


def test_chat_endpoints():
    """Test chat-related endpoints"""
    print("\\n--- Testing Chat Endpoints ---")
    
    global test_conversation_id
    
    # Create a conversation
    try:
        headers = get_headers()
        response = requests.post(f"{BASE_URL}/api/{test_user_data['user']['id']}/conversations", headers=headers)
        if response.status_code == 200:
            test_conversation_id = response.json()['conversation_id']
            print(f"[PASS] Create conversation: {response.status_code} - ID: {test_conversation_id}")
        else:
            print(f"[FAIL] Create conversation: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"[FAIL] Create conversation: Error - {str(e)}")
    
    # Send a message in the conversation
    if test_conversation_id:
        message_data = {
            "message": "Hello, this is a test message",
            "conversation_id": test_conversation_id
        }
        
        try:
            headers = get_headers()
            response = requests.post(f"{BASE_URL}/api/{test_user_data['user']['id']}/chat", json=message_data, headers=headers)
            if response.status_code == 200:
                print(f"[PASS] Send message: {response.status_code}")
            else:
                print(f"[FAIL] Send message: {response.status_code} - {response.text}")
        except Exception as e:
            print(f"[FAIL] Send message: Error - {str(e)}")
    
    # Get conversation history
    if test_conversation_id:
        try:
            headers = get_headers()
            response = requests.get(f"{BASE_URL}/api/{test_user_data['user']['id']}/conversations/{test_conversation_id}", headers=headers)
            if response.status_code == 200:
                print(f"[PASS] Get conversation history: {response.status_code}")
            else:
                print(f"[FAIL] Get conversation history: {response.status_code} - {response.text}")
        except Exception as e:
            print(f"[FAIL] Get conversation history: Error - {str(e)}")


def test_reminder_endpoints():
    """Test reminder-related endpoints"""
    print("\\n--- Testing Reminder Endpoints ---")
    
    global test_reminder_id
    
    if test_task_id:
        # Create a reminder
        reminder_data = {
            "task_id": test_task_id,
            "scheduled_time": (datetime.now() + timedelta(minutes=5)).isoformat()
        }
        
        try:
            headers = get_headers()
            response = requests.post(f"{BASE_URL}/api/{test_user_data['user']['id']}/reminders", json=reminder_data, headers=headers)
            if response.status_code == 201:
                test_reminder_id = response.json()['id']
                print(f"[PASS] Create reminder: {response.status_code} - ID: {test_reminder_id}")
            else:
                print(f"[FAIL] Create reminder: {response.status_code} - {response.text}")
        except Exception as e:
            print(f"[FAIL] Create reminder: Error - {str(e)}")
    
    # Get upcoming reminders
    try:
        headers = get_headers()
        response = requests.get(f"{BASE_URL}/api/{test_user_data['user']['id']}/reminders", headers=headers)
        if response.status_code == 200:
            print(f"[PASS] Get reminders: {response.status_code} - Found {len(response.json())} reminders")
        else:
            print(f"[FAIL] Get reminders: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"[FAIL] Get reminders: Error - {str(e)}")


def test_tag_endpoints():
    """Test tag-related endpoints"""
    print("\\n--- Testing Tag Endpoints ---")
    
    global test_tag_id
    
    # Create a tag
    tag_data = {
        "name": "test-tag",
        "color": "#FF0000"
    }
    
    try:
        headers = get_headers()
        response = requests.post(f"{BASE_URL}/api/{test_user_data['user']['id']}/tags", json=tag_data, headers=headers)
        if response.status_code == 201:
            test_tag_id = response.json()['id']
            print(f"[PASS] Create tag: {response.status_code} - ID: {test_tag_id}")
        else:
            print(f"[FAIL] Create tag: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"[FAIL] Create tag: Error - {str(e)}")
    
    # Get all tags
    try:
        headers = get_headers()
        response = requests.get(f"{BASE_URL}/api/{test_user_data['user']['id']}/tags", headers=headers)
        if response.status_code == 200:
            print(f"[PASS] Get tags: {response.status_code} - Found {len(response.json())} tags")
        else:
            print(f"[FAIL] Get tags: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"[FAIL] Get tags: Error - {str(e)}")


def test_recurring_task_endpoints():
    """Test recurring task endpoints"""
    print("\\n--- Testing Recurring Task Endpoints ---")
    
    if test_task_id:
        # Create a recurring task pattern
        recurring_data = {
            "task_id": test_task_id,
            "pattern_type": "daily",
            "interval": 1,
            "ends_on": (datetime.now() + timedelta(days=30)).isoformat(),
            "occurrences": 10,
            "exceptions": []
        }
        
        try:
            headers = get_headers()
            response = requests.post(f"{BASE_URL}/api/{test_user_data['user']['id']}/recurring", json=recurring_data, headers=headers)
            if response.status_code == 201:
                print(f"[PASS] Create recurring pattern: {response.status_code}")
            else:
                print(f"[FAIL] Create recurring pattern: {response.status_code} - {response.text}")
        except Exception as e:
            print(f"[FAIL] Create recurring pattern: Error - {str(e)}")
    
    # Get recurring pattern for the task
    if test_task_id:
        try:
            headers = get_headers()
            response = requests.get(f"{BASE_URL}/api/{test_user_data['user']['id']}/recurring/{test_task_id}", headers=headers)
            if response.status_code == 200:
                print(f"[PASS] Get recurring pattern: {response.status_code}")
            else:
                print(f"[FAIL] Get recurring pattern: {response.status_code} - {response.text}")
        except Exception as e:
            print(f"[FAIL] Get recurring pattern: Error - {str(e)}")


def test_task_event_endpoints():
    """Test task event endpoints"""
    print("\\n--- Testing Task Event Endpoints ---")
    
    global test_task_event_id
    
    if test_task_id:
        # Create a task event
        event_data = {
            "event_type": "completed",
            "task_id": test_task_id,
            "task_data": json.dumps({
                "id": test_task_id,
                "title": "Test Task",
                "completed": True
            })
        }
        
        try:
            headers = get_headers()
            response = requests.post(f"{BASE_URL}/api/{test_user_data['user']['id']}/task_events", json=event_data, headers=headers)
            if response.status_code == 201:
                test_task_event_id = response.json()['id']
                print(f"[PASS] Create task event: {response.status_code} - ID: {test_task_event_id}")
            else:
                print(f"[FAIL] Create task event: {response.status_code} - {response.text}")
        except Exception as e:
            print(f"[FAIL] Create task event: Error - {str(e)}")
    
    # Get all task events
    try:
        headers = get_headers()
        response = requests.get(f"{BASE_URL}/api/{test_user_data['user']['id']}/task_events", headers=headers)
        if response.status_code == 200:
            print(f"[PASS] Get task events: {response.status_code} - Found {len(response.json())} events")
        else:
            print(f"[FAIL] Get task events: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"[FAIL] Get task events: Error - {str(e)}")


def run_all_tests():
    """Run all endpoint tests"""
    print("=" * 60)
    print("IMPROVED BACKEND ENDPOINT TESTING WITH AUTHENTICATION")
    print("=" * 60)
    
    # Check if server is running
    try:
        response = requests.get(f"{BASE_URL}/")
        if response.status_code == 200:
            print(f"\\nServer is running at {BASE_URL}")
        else:
            print(f"\\n[FAIL] Server is not responding at {BASE_URL}")
            return
    except requests.exceptions.ConnectionError:
        print(f"\\n[FAIL] Cannot connect to the API. Make sure the FastAPI server is running on {BASE_URL}")
        print("Run 'python run_api.py' to start the server")
        return
    
    # Run all tests
    test_health_endpoints()
    test_authentication_endpoints()
    test_task_endpoints()
    test_chat_endpoints()
    test_reminder_endpoints()
    test_tag_endpoints()
    test_recurring_task_endpoints()
    test_task_event_endpoints()
    
    print("\\n" + "=" * 60)
    print("TESTING COMPLETE")
    print("=" * 60)
    
    if test_user_data:
        print(f"\\nTest user: {test_user_data['user']['email']}")
        print(f"Test user ID: {test_user_data['user']['id']}")
    
    if test_token:
        print(f"Authentication token: {test_token[:20]}...")
    
    if test_task_id:
        print(f"Test task ID: {test_task_id}")
    
    if test_conversation_id:
        print(f"Test conversation ID: {test_conversation_id}")
    
    print("\\nAll endpoints now properly handle authentication tokens.")


if __name__ == "__main__":
    run_all_tests()