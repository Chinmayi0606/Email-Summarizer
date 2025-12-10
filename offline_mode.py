# Offline mode for testing when network is unavailable
def get_sample_emails():
    return [
        {
            'id': '1',
            'subject': 'Meeting Tomorrow',
            'sender': 'boss@company.com',
            'date': 'Today 2:30 PM',
            'body': 'Hi, we have an important meeting tomorrow at 10 AM. Please prepare the quarterly reports and bring your laptop. The meeting will be in conference room A.'
        },
        {
            'id': '2', 
            'subject': 'Project Update',
            'sender': 'team@company.com',
            'date': 'Yesterday 4:15 PM',
            'body': 'The project is progressing well. We have completed 80% of the development phase. The testing phase will begin next week. Please review the attached documents.'
        },
        {
            'id': '3',
            'subject': 'Invoice Payment',
            'sender': 'billing@service.com', 
            'date': 'Dec 15, 2024',
            'body': 'Your monthly subscription payment of $29.99 is due. Please update your payment method to avoid service interruption. Thank you for your business.'
        }
    ]