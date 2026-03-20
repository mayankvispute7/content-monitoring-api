from django.utils.dateparse import parse_datetime
from .models import Keyword, ContentItem, Flag

# 1. OUR MOCK DATA (Dummy Articles)
MOCK_DATA = [
    {
        "title": "Learn Django Fast", 
        "body": "Django is a powerful Python framework for the backend.", 
        "source": "mock", 
        "last_updated": "2026-03-20T10:00:00Z"
    },
    {
        "title": "Cooking Tips", 
        "body": "Best recipes for beginners. No python here.", 
        "source": "mock", 
        "last_updated": "2026-03-20T10:00:00Z"
    },
    {
        "title": "Data Pipeline Automation", 
        "body": "How to build a data pipeline using modern tools.", 
        "source": "mock", 
        "last_updated": "2026-03-21T10:00:00Z"
    }
]

# 2. OUR SCORING LOGIC
def calculate_score(keyword_name, title, body):
    # Convert everything to lowercase so "Python" matches "python"
    kw = keyword_name.lower()
    t = title.lower()
    b = body.lower()
    
    if kw == t:
        return 100  # Exact title match
    elif kw in t:
        return 70   # Partial title match
    elif kw in b:
        return 40   # Body match
    
    return 0        # No match

# 3. OUR SCANNER & SUPPRESSION LOGIC
def run_content_scan():
    for item in MOCK_DATA:
        incoming_date = parse_datetime(item['last_updated'])
        
        # Check if we already have this article saved in our DB
        content_item = ContentItem.objects.filter(title=item['title'], source=item['source']).first()
        content_was_updated = False
        
        if content_item:
            # Article exists! Did it change since we last scanned it?
            if content_item.last_updated < incoming_date:
                content_item.body = item['body']
                content_item.last_updated = incoming_date
                content_item.save()
                content_was_updated = True
        else:
            # New article, create it!
            content_item = ContentItem.objects.create(
                title=item['title'],
                source=item['source'],
                body=item['body'],
                last_updated=incoming_date
            )
        
        # Now, check all our keywords against this content
        keywords = Keyword.objects.all()
        for keyword in keywords:
            score = calculate_score(keyword.name, content_item.title, content_item.body)
            
            if score > 0:
                # We found a match! Check if a flag already exists for this keyword+article combo
                flag = Flag.objects.filter(keyword=keyword, content_item=content_item).first()
                
                if flag:
                    # Update the score in case the content changed
                    flag.score = score
                    
                    # --- THE SUPPRESSION RULE ---
                    if flag.status == 'irrelevant':
                        if content_was_updated:
                            # Content changed! Bring it back for review.
                            flag.status = 'pending' 
                            flag.save()
                        else:
                            # Content didn't change. Keep it suppressed (do nothing).
                            pass 
                    else:
                        # If it's pending or relevant, just save the updated score
                        flag.save() 
                else:
                    # No flag exists yet, create a fresh one
                    Flag.objects.create(
                        keyword=keyword,
                        content_item=content_item,
                        score=score,
                        status='pending'
                    )
                    
    return {"message": "Scan complete!"}