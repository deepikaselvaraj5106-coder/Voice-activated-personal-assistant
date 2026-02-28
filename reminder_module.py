"""Reminder Module for Voice Assistant"""
import json
import os
from datetime import datetime, timedelta
from config import REMINDERS_FILE


class ReminderManager:
    """Manages reminders and notifications"""
    
    def __init__(self):
        self.reminders_file = REMINDERS_FILE
        self.reminders = self._load_reminders()
    
    def _load_reminders(self):
        """Load reminders from file"""
        if os.path.exists(self.reminders_file):
            try:
                with open(self.reminders_file, 'r') as f:
                    return json.load(f)
            except Exception as e:
                print(f"Error loading reminders: {e}")
                return []
        return []
    
    def _save_reminders(self):
        """Save reminders to file"""
        try:
            with open(self.reminders_file, 'w') as f:
                json.dump(self.reminders, f, indent=4)
        except Exception as e:
            print(f"Error saving reminders: {e}")
    
    def add_reminder(self, message, time_str=None):
        """
        Add a new reminder
        
        Args:
            message (str): The reminder message
            time_str (str): Time specification (e.g., "in 5 minutes", "at 3 PM", "tomorrow at 9 AM")
            
        Returns:
            tuple: (success, message)
        """
        try:
            reminder_time = self._parse_time_string(time_str)
            if not reminder_time:
                return False, "Could not parse time. Please specify time more clearly."
            
            reminder = {
                'id': len(self.reminders) + 1,
                'message': message,
                'time': reminder_time.isoformat(),
                'created': datetime.now().isoformat(),
                'completed': False
            }
            
            self.reminders.append(reminder)
            self._save_reminders()
            
            time_display = reminder_time.strftime('%Y-%m-%d %H:%M:%S')
            return True, f"Reminder set for {time_display}: {message}"
        
        except Exception as e:
            return False, f"Error setting reminder: {str(e)}"
    
    def _parse_time_string(self, time_str):
        """
        Parse various time formats
        
        Args:
            time_str (str): Time specification
            
        Returns:
            datetime: Parsed datetime or None
        """
        if not time_str:
            return datetime.now() + timedelta(minutes=1)
        
        time_str = time_str.lower().strip()
        
        # Parse "in X minutes/hours"
        if 'in' in time_str:
            try:
                parts = time_str.replace('in', '').strip().split()
                if len(parts) >= 2:
                    amount = int(parts[0])
                    unit = parts[1]
                    
                    if 'minute' in unit:
                        return datetime.now() + timedelta(minutes=amount)
                    elif 'hour' in unit:
                        return datetime.now() + timedelta(hours=amount)
                    elif 'second' in unit:
                        return datetime.now() + timedelta(seconds=amount)
            except:
                pass
        
        # Parse "at X time" or specific time
        try:
            if 'at' in time_str:
                time_part = time_str.split('at')[-1].strip()
                # Try to parse time like "3:30 PM"
                for fmt in ['%I:%M %p', '%I:%M%p', '%H:%M']:
                    try:
                        parsed_time = datetime.strptime(time_part, fmt).time()
                        result = datetime.combine(datetime.now().date(), parsed_time)
                        if result < datetime.now():
                            result += timedelta(days=1)
                        return result
                    except:
                        continue
        except:
            pass
        
        # Default: 5 minutes from now
        return datetime.now() + timedelta(minutes=5)
    
    def list_reminders(self):
        """Get list of pending reminders"""
        pending = [r for r in self.reminders if not r['completed']]
        return pending
    
    def get_reminders_message(self):
        """Get formatted message of pending reminders"""
        pending = self.list_reminders()
        
        if not pending:
            return "You have no pending reminders."
        
        message = f"You have {len(pending)} reminder"
        message += "s: " if len(pending) > 1 else ": "
        
        for i, reminder in enumerate(pending[:5], 1):
            reminder_time = datetime.fromisoformat(reminder['time'])
            time_str = reminder_time.strftime('%I:%M %p')
            message += f"Number {i}: {reminder['message']} at {time_str}. "
        
        if len(pending) > 5:
            message += f"And {len(pending) - 5} more reminders."
        
        return message
    
    def check_reminders(self):
        """Check if any reminders are due and return them"""
        now = datetime.now()
        due_reminders = []
        
        for reminder in self.reminders:
            if reminder['completed']:
                continue
            
            reminder_time = datetime.fromisoformat(reminder['time'])
            if reminder_time <= now:
                due_reminders.append(reminder)
                reminder['completed'] = True
        
        if due_reminders:
            self._save_reminders()
        
        return due_reminders
    
    def delete_reminder(self, reminder_id):
        """Delete a specific reminder"""
        for i, reminder in enumerate(self.reminders):
            if reminder['id'] == reminder_id:
                self.reminders.pop(i)
                self._save_reminders()
                return True, f"Reminder {reminder_id} deleted."
        
        return False, f"Reminder {reminder_id} not found."
    
    def clear_completed(self):
        """Remove completed reminders"""
        original_count = len(self.reminders)
        self.reminders = [r for r in self.reminders if not r['completed']]
        self._save_reminders()
        return original_count - len(self.reminders)
