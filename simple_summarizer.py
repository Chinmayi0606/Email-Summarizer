import re

class SimpleSummarizer:
    def summarize_email(self, email_content):
        # Clean the content
        content = re.sub(r'<[^>]+>', '', email_content)  # Remove HTML tags
        content = re.sub(r'http[s]?://\S+', '[URL]', content)  # Replace URLs
        content = re.sub(r'\s+', ' ', content).strip()  # Clean whitespace
        
        # Remove common email headers and footers
        content = re.sub(r'From:.*?\n', '', content)
        content = re.sub(r'To:.*?\n', '', content)
        content = re.sub(r'Subject:.*?\n', '', content)
        content = re.sub(r'Date:.*?\n', '', content)
        
        # Extract meaningful sentences
        sentences = re.split(r'[.!?]+', content)
        meaningful_sentences = []
        
        for sentence in sentences:
            sentence = sentence.strip()
            # Filter out short, meaningless, or header-like sentences
            if (len(sentence) > 15 and 
                not sentence.startswith('>') and
                not sentence.lower().startswith('dear') and
                not sentence.lower().startswith('hi') and
                not sentence.lower().startswith('hello') and
                not 'unsubscribe' in sentence.lower() and
                not 'click here' in sentence.lower()):
                meaningful_sentences.append(sentence)
        
        if not meaningful_sentences:
            # Try to extract first meaningful paragraph
            paragraphs = content.split('\n\n')
            for para in paragraphs:
                para = para.strip()
                if len(para) > 30:
                    return para[:150] + "..."
            return "This email contains information that requires your attention."
        
        # Create summary from best sentences
        if len(meaningful_sentences) >= 2:
            summary = f"{meaningful_sentences[0]}. {meaningful_sentences[1]}."
        else:
            summary = f"{meaningful_sentences[0]}."
        
        # Limit length
        if len(summary) > 250:
            summary = summary[:250] + "..."
        
        return summary