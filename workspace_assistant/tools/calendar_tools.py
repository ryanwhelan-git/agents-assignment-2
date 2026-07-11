"""
Option A: Calendar Assistant Tools

Implement at least 3 tools for Google Calendar operations.
"""

from typing import Optional
from tools.auth import get_calendar_service

def list_upcoming_events(max_results: int = 10) -> dict:
    """List upcoming calendar events.

    Args:
        max_results: Maximum number of events to return.

    Returns:
        dict with 'status' and 'events' keys.
    """
    try:
        service = get_calendar_service()
        events_result = service.events().list(
            calendarId='primary', maxResults=max_results
        ).execute()
        return {"status": "success", "events": events_result.get("items", [])}
    except Exception as e:
        return {"status": "error", "message": str(e)}

def create_event(summary: str, start_time: str, end_time: str) -> dict:
    """Create a new event in the Google Calendar.

    Args:
        summary: The title of the event.
        start_time: ISO format start time.
        end_time: ISO format end time.

    Returns:
        dict with 'status' and message.
    """
    try:
        service = get_calendar_service()
        event = {
            'summary': summary,
            'start': {'dateTime': start_time},
            'end': {'dateTime': end_time},
        }
        service.events().insert(calendarId='primary', body=event).execute()
        return {"status": "success", "message": f"Event '{summary}' created."}
    except Exception as e:
        return {"status": "error", "message": str(e)}

def delete_event(event_id: str) -> dict:
    """Delete an event from the Google Calendar by ID.

    Args:
        event_id: The ID of the event to delete.

    Returns:
        dict with 'status' and message.
    """
    try:
        service = get_calendar_service()
        service.events().delete(calendarId='primary', eventId=event_id).execute()
        return {"status": "success", "message": f"Event {event_id} deleted."}
    except Exception as e:
        return {"status": "error", "message": str(e)}

# Export raw functions for testing; they'll be wrapped by the agent
calendar_tools = [list_upcoming_events, create_event, delete_event]