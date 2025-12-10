import imaplib
import os
from dotenv import load_dotenv

load_dotenv()

email_user = os.getenv('GMAIL_EMAIL')
email_pass = os.getenv('GMAIL_APP_PASSWORD')

print(f"Testing Gmail connection for: {email_user}")
print(f"App password: {email_pass[:4]}****{email_pass[-4:]}")

try:
    # Test IMAP connection
    imap = imaplib.IMAP4_SSL("imap.gmail.com")
    print("[OK] Connected to Gmail IMAP server")
    
    # Test login
    imap.login(email_user, email_pass)
    print("[OK] Login successful!")
    
    # Test mailbox selection
    imap.select("inbox")
    print("[OK] Inbox selected successfully")
    
    # Test email count
    status, messages = imap.search(None, "ALL")
    email_count = len(messages[0].split())
    print(f"[OK] Found {email_count} emails in inbox")
    
    imap.close()
    imap.logout()
    print("[OK] Connection closed successfully")
    
except imaplib.IMAP4.error as e:
    print(f"[ERROR] IMAP Error: {e}")
    print("[FIX] Check if 2-Step Verification is enabled")
    print("[FIX] Verify the app password is correct")
    
except Exception as e:
    print(f"[ERROR] Connection Error: {e}")
    print("[FIX] Check internet connection")
    print("[FIX] Try generating a new app password")