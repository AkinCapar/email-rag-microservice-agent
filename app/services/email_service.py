import os.path
from typing import List, Dict, Any
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
import base64
from email.message import EmailMessage


SCOPES = [
    'https://www.googleapis.com/auth/gmail.readonly',
    'https://www.googleapis.com/auth/gmail.send',
    'https://www.googleapis.com/auth/gmail.modify'
]

class GmailService:
    def __init__(self) -> None:
        """
        Initializes the Gmail API service.
        Handles OAuth 2.0 authorization automatically using credentials.json.
        Generates and uses token.json for subsequent authentications.
        """
        self.creds = None
    
        if os.path.exists('token.json'):
            self.creds = Credentials.from_authorized_user_file('token.json', SCOPES)
            
        if not self.creds or not self.creds.valid:
            if self.creds and self.creds.expired and self.creds.refresh_token:
                self.creds.refresh(Request())
            else:
                flow = InstalledAppFlow.from_client_secrets_file('credentials.json', SCOPES)
                self.creds = flow.run_local_server(port=0)
            
            with open('token.json', 'w') as token:
                token.write(self.creds.to_json())

        self.service = build('gmail', 'v1', credentials=self.creds)

    def __init__(self) -> None:
        self.creds = None
    
        if os.path.exists('token.json'):
            self.creds = Credentials.from_authorized_user_file('token.json', SCOPES)
            
        if not self.creds or not self.creds.valid:
            try:
                if self.creds and self.creds.expired and self.creds.refresh_token:
                    self.creds.refresh(Request())
            except Exception:
                self.creds = None

            if not self.creds:
                flow = InstalledAppFlow.from_client_secrets_file('credentials.json', SCOPES)
                self.creds = flow.run_local_server(port=0)
            
            with open('token.json', 'w') as token:
                token.write(self.creds.to_json())

        self.service = build('gmail', 'v1', credentials=self.creds)

    def get_unread_emails(self, max_results: int = 5) -> List[Dict[str, str]]:
        """
        Fetches unread emails from the user's INBOX.
        
        Args:
            max_results (int): Maximum number of emails to retrieve.
            
        Returns:
            List[Dict[str, str]]: A list of dictionaries containing email details.
        """
        try:
            results = self.service.users().messages().list(
                userId='me', 
                labelIds=['INBOX', 'UNREAD'],
                maxResults=max_results
            ).execute()
            
            messages = results.get('messages', [])
            email_data_list = []

            if not messages:
                return []

            for msg in messages:
                msg_detail = self.service.users().messages().get(
                    userId='me', id=msg['id'], format='full'
                ).execute()
                
                headers = msg_detail['payload']['headers']
                subject = next((h['value'] for h in headers if h['name'] == 'Subject'), 'No Subject')
                sender = next((h['value'] for h in headers if h['name'] == 'From'), 'Unknown Sender')
                
                snippet = msg_detail.get('snippet', '')

                email_data_list.append({
                    'id': msg['id'],
                    'subject': subject,
                    'sender': sender,
                    'snippet': snippet
                })
                
            return email_data_list

        except HttpError as error:
            print(f"An error occurred while fetching emails: {error}")
            return []
        
    def create_draft(self, to: str, subject: str, body: str) -> Dict[str, Any]:
        """
        Creates an email draft in the authenticated user's Gmail account.
        """
        try:
            message = EmailMessage()
            message.set_content(body)
            message['To'] = to
            message['Subject'] = subject

            encoded_message = base64.urlsafe_b64encode(message.as_bytes()).decode()

            create_message = {
                'message': {
                    'raw': encoded_message
                }
            }

            draft = self.service.users().drafts().create(
                userId='me',
                body=create_message
            ).execute()

            return draft

        except Exception as e:
            print(f"Gmail API Error (create_draft): {str(e)}")
            raise e
        
    def mark_as_read(self, email_id: str) -> None:
        """
        Removes the 'UNREAD' label from the specified email, 
        marking it as read in the Gmail inbox.
        """
        try:
            self.service.users().messages().modify(
                userId='me',
                id=email_id,
                body={'removeLabelIds': ['UNREAD']}
            ).execute()
            print(f"--- GMAIL: EMAIL {email_id} MARKED AS READ ---")
        except Exception as e:
            print(f"Gmail API Error (mark_as_read): {str(e)}")
            raise e
    
    def get_label_id(self, label_name: str) -> str:
        """
        Fetches the internal Gmail ID for a given label name.
        """
        try:
            results = self.service.users().labels().list(userId='me').execute()
            labels = results.get('labels', [])
            
            for label in labels:
                if label['name'].lower() == label_name.lower():
                    return label['id']
            
            print(f"Warning: Label '{label_name}' not found in Gmail!")
            return None
        except Exception as e:
            print(f"Gmail API Error (get_label_id): {str(e)}")
            return None

    def move_email(self, email_id: str, target_label_name: str) -> None:
        """
        Moves an email to a specific label by adding the new label 
        and removing it from the INBOX and UNREAD.
        """
        label_id = self.get_label_id(target_label_name)
        
        if not label_id:
            print(f"Cannot move email {email_id}. Target label '{target_label_name}' is missing.")
            self.mark_as_read(email_id)
            return

        try:
            self.service.users().messages().modify(
                userId='me',
                id=email_id,
                body={
                    'addLabelIds': [label_id],
                    'removeLabelIds': ['INBOX', 'UNREAD']
                }
            ).execute()
            print(f"--- GMAIL: EMAIL {email_id} MOVED TO '{target_label_name.upper()}' ---")
        except Exception as e:
            print(f"Gmail API Error (move_email): {str(e)}")
            raise e