import imaplib
import email
from email.header import decode_header
import os
from dotenv import load_dotenv

load_dotenv()

class EmailFetcher:
    def __init__(self, email_user=None, email_pass=None):
        self.email_user = email_user or os.getenv('GMAIL_EMAIL')
        self.email_pass = email_pass or os.getenv('GMAIL_APP_PASSWORD')
        self.imap = None
    
    def connect(self):
        if not self.email_user or not self.email_pass:
            raise Exception('Email credentials are required')
        try:
            self.imap = imaplib.IMAP4_SSL("imap.gmail.com")
            self.imap.login(self.email_user, self.email_pass)
            self.imap.select("inbox")
        except Exception as e:
            raise Exception(f'Gmail connection failed: {str(e)}')
    
    def get_emails(self, limit=10):
        status, messages = self.imap.search(None, "ALL")
        all_email_ids = messages[0].split()
        
        # Get the actual number of emails (don't exceed what's available)
        actual_count = len(all_email_ids)
        emails_to_fetch = min(limit, actual_count)
        
        # Get the most recent emails
        email_ids = all_email_ids[-emails_to_fetch:] if emails_to_fetch > 0 else []
        
        emails = []
        print(f"Total emails in inbox: {actual_count}")
        print(f"Processing {len(email_ids)} emails...")
        for i, email_id in enumerate(email_ids):
            try:
                status, msg_data = self.imap.fetch(email_id, "(RFC822)")
                msg = email.message_from_bytes(msg_data[0][1])
                print(f"Processing email {i+1}/{len(email_ids)}")
            except Exception as e:
                print(f"Error processing email {i+1}: {e}")
                continue
            
            try:
                subject_header = msg["Subject"]
                if subject_header:
                    subject = decode_header(subject_header)[0][0]
                    if isinstance(subject, bytes):
                        subject = subject.decode()
                else:
                    subject = "(No Subject)"
            except Exception as e:
                subject = "(Subject decode error)"
            
            sender = msg.get("From")
            date = msg.get("Date")
            
            body = ""
            if msg.is_multipart():
                for part in msg.walk():
                    content_type = part.get_content_type()
                    if content_type == "text/plain":
                        try:
                            body = part.get_payload(decode=True).decode('utf-8', errors='ignore')
                            break
                        except:
                            continue
                    elif content_type == "text/html" and not body:
                        try:
                            import re
                            html_body = part.get_payload(decode=True).decode('utf-8', errors='ignore')
                            # Remove HTML tags
                            body = re.sub(r'<[^>]+>', ' ', html_body)
                            body = re.sub(r'\s+', ' ', body).strip()
                        except:
                            continue
            else:
                try:
                    body = msg.get_payload(decode=True).decode('utf-8', errors='ignore')
                except:
                    body = str(msg.get_payload())
            
            try:
                emails.append({
                    'id': email_id.decode(),
                    'subject': subject,
                    'sender': sender,
                    'date': date,
                    'body': body[:2000] if body else "No content available"  # Limit body length
                })
                print(f"Successfully processed email: {subject[:50]}...")
            except Exception as e:
                print(f"Error appending email: {e}")
                continue
        
        return emails
    
    def get_total_email_count(self):
        """Get the total number of emails in inbox"""
        status, messages = self.imap.search(None, "ALL")
        return len(messages[0].split()) if messages[0] else 0
    
    def close(self):
        if self.imap:
            self.imap.close()
            self.imap.logout()