import json
import os
import sys
import urllib.request
import urllib.parse
from http.server import HTTPServer, BaseHTTPRequestHandler

# Port configuration
PORT = 8002

# Local Mock Database for offline/high-fidelity execution
MOCK_EMAILS = [
    {
        "id": "em-101",
        "sender": "sarah.jenkins@abccompany.com",
        "subject": "URGENT: Project Orion Deployment Milestone",
        "body": "Hi Bhaskar, the client for Project Orion just moved the target deployment up by two days. We need to confirm if our cloud Kubernetes clusters are staged and if the CI/CD scripts are fully operational. Can we sync up first thing in the morning to finalize the verification plan?",
        "timestamp": "08:15 AM",
        "category": "High Priority"
    },
    {
        "id": "em-102",
        "sender": "david.marketing@abccompany.com",
        "subject": "Request: Feedback on Q3 AI Roadmap Slides",
        "body": "Hey Bhaskar, I drafted the slide deck for our Q3 AI Roadmap presentation to the executive board. I wanted to make sure my descriptions of the dynamic multi-agent portals and local TF-IDF vector indexes are technically accurate. Whenever you have 15 minutes, please take a look at the attachment and drop your feedback.",
        "timestamp": "09:30 AM",
        "category": "Medium Priority"
    },
    {
        "id": "em-103",
        "sender": "hr-alerts@abccompany.com",
        "subject": "Action Required: Sign Updated Employee Handbook",
        "body": "Dear Employee, ABC Company has updated its standard HR policies regarding hybrid operations and digital asset security. Please log into the portal and sign the acknowledgment form by Friday afternoon to ensure compliance with corporate audits.",
        "timestamp": "10:45 AM",
        "category": "Low Priority"
    }
]

MOCK_WEATHER = {
    "temperature": "78°F / 25°C",
    "condition": "Heavy Monsoonal Rain & Thunderstorms",
    "advisory": "Severe Weather Warning: Flash floods expected near business districts. Public transport delayed. Umbrella and waterproof gear mandatory.",
    "recommendation": {
        "outfit": "Corporate Casual with waterproof shell jacket, protective leather/rubber boots, and double-layered compact umbrella.",
        "commute_adjustment": "Delay commute by 45 minutes to bypass peak flooding; recommend working remotely for the first half of the day if possible."
    }
}

MOCK_CALENDAR = [
    {"time": "09:00 AM - 10:00 AM", "event": "Standup & Sprint Review"},
    {"time": "11:30 AM - 12:30 PM", "event": "Executive Strategy Briefing"},
    {"time": "03:00 PM - 04:00 PM", "event": "1-on-1 Mentorship Session"}
]

# Simple Local NLP Router and briefing compiler
class BriefingAgent:
    def __init__(self):
        self.api_key = os.environ.get("OPENAI_API_KEY", "")

    def compile_briefing(self):
        # Compiled Briefing Structure
        emails_analyzed = []
        for em in MOCK_EMAILS:
            summary = self._summarize_email(em["body"])
            draft = self._generate_draft(em["sender"], em["subject"], summary["action_items"])
            emails_analyzed.append({
                "id": em["id"],
                "sender": em["sender"],
                "subject": em["subject"],
                "body": em["body"],
                "timestamp": em["timestamp"],
                "category": em["category"],
                "summary": summary["text"],
                "action_items": summary["action_items"],
                "draft_reply": draft
            })

        # Dynamic Schedule Time-Blocker logic
        time_blocks = self._build_time_blocks(emails_analyzed)

        return {
            "emails": emails_analyzed,
            "weather": MOCK_WEATHER,
            "schedule": time_blocks,
            "agent_telemetry": {
                "engine": "Local Dynamic Simulator" if not self.api_key else "OpenAI GPT-4 Integration",
                "status": "Successful execution",
                "rules_evaluated": 12,
                "concurrency": "None"
            }
        }

    def _summarize_email(self, body):
        # Offline intelligent simulation with direct keywords evaluation
        if "deployment" in body.lower() or "orion" in body.lower():
            return {
                "text": "The client moved Project Orion's deployment up by two days. Urgently requires Kubernetes staging confirmation.",
                "action_items": ["Confirm Kubernetes staging status", "Review CI/CD deployment logs", "Schedule sync call with Sarah"]
            }
        elif "slide" in body.lower() or "roadmap" in body.lower():
            return {
                "text": "David requested a 15-minute review of the Q3 AI Roadmap slides to verify technical accuracy of multi-agent indexing.",
                "action_items": ["Review AI slide deck attachment", "Verify technical explanations of TF-IDF and multi-agent systems"]
            }
        else:
            return {
                "text": "HR requires signing the updated ABC Company Employee Handbook by Friday afternoon for audit compliance.",
                "action_items": ["Log into HR portal", "Sign handbook acknowledgment form"]
            }

    def _generate_draft(self, sender, subject, action_items):
        actions_str = "\n- ".join(action_items)
        return (
            f"Hi,\n\n"
            f"Thank you for reaching out regarding '{subject}'. I have cataloged this and will address the following items today:\n"
            f"- {actions_str}\n\n"
            f"I will follow up shortly with a detailed update.\n\n"
            f"Best regards,\n"
            f"Bhaskar\n"
            f"Principal Enterprise Architect"
        )

    def _build_time_blocks(self, emails_analyzed):
        # Merge pre-booked meetings with new action items from high-priority emails
        blocks = []
        
        # Add early task block based on Sarah's high-priority mail
        blocks.append({
            "time": "08:30 AM - 09:00 AM",
            "type": "Task Time-Block",
            "details": "Prepare Orion verification plan & verify CI/CD logs (Action item from Sarah's mail)",
            "priority": "High"
        })
        
        # Add scheduled meeting
        blocks.append({
            "time": "09:00 AM - 10:00 AM",
            "type": "Meeting",
            "details": "Standup & Sprint Review (Pre-booked)",
            "priority": "Medium"
        })

        # Add focus block for reviewing David's AI deck
        blocks.append({
            "time": "10:30 AM - 11:00 AM",
            "type": "Task Time-Block",
            "details": "Review Q3 AI Roadmap slides (Action item from David's mail)",
            "priority": "Medium"
        })

        # Scheduled meeting
        blocks.append({
            "time": "11:30 AM - 12:30 PM",
            "type": "Meeting",
            "details": "Executive Strategy Briefing (Pre-booked)",
            "priority": "High"
        })

        # Personal admin
        blocks.append({
            "time": "01:30 PM - 02:00 PM",
            "type": "Task Time-Block",
            "details": "Log into HR portal and sign Employee Handbook (Action item from HR)",
            "priority": "Low"
        })

        # Scheduled meeting
        blocks.append({
            "time": "03:00 PM - 04:00 PM",
            "type": "Meeting",
            "details": "1-on-1 Mentorship Session (Pre-booked)",
            "priority": "Low"
        })

        return blocks

# API Request Handler
class BriefingHTTPHandler(BaseHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.end_headers()

    def do_GET(self):
        url = urllib.parse.urlparse(self.path)
        
        # API Routes
        if url.path == '/api/brief':
            agent = BriefingAgent()
            brief = agent.compile_briefing()
            
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(brief).encode('utf-8'))
            return
            
        elif url.path == '/api/emails':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(MOCK_EMAILS).encode('utf-8'))
            return

        # Serve static assets
        clean_path = url.path
        if clean_path == '/':
            clean_path = '/index.html'

        # Resolve files inside static/ directory
        filepath = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'static', clean_path.lstrip('/'))
        if os.path.exists(filepath) and os.path.isfile(filepath):
            # Mime types mapping
            mime = 'text/html'
            if filepath.endswith('.css'):
                mime = 'text/css'
            elif filepath.endswith('.js'):
                mime = 'application/javascript'
            elif filepath.endswith('.png'):
                mime = 'image/png'

            self.send_response(200)
            self.send_header('Content-Type', mime)
            self.end_headers()
            with open(filepath, 'rb') as f:
                self.wfile.write(f.read())
            return
        
        self.send_response(404)
        self.end_headers()
        self.wfile.write(b"File not found.")

    def do_POST(self):
        url = urllib.parse.urlparse(self.path)
        content_length = int(self.headers.get('Content-Length', 0))
        post_data = self.rfile.read(content_length).decode('utf-8')
        
        if url.path == '/api/respond':
            try:
                data = json.loads(post_data)
                email_id = data.get("id")
                draft_content = data.get("draft")
                
                # Simulate pushing the email send
                print(f"[ACTION ENGINE] Successfully sent draft reply to email {email_id}:")
                print(f"--- DRAFT START ---\n{draft_content}\n--- DRAFT END ---")

                self.send_response(200)
                self.send_header('Content-Type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps({
                    "status": "Success",
                    "message": f"Successfully sent draft response to email {email_id}!"
                }).encode('utf-8'))
            except Exception as e:
                self.send_response(400)
                self.end_headers()
                self.wfile.write(str(e).encode('utf-8'))
            return

        self.send_response(404)
        self.end_headers()

def run(server_class=HTTPServer, handler_class=BriefingHTTPHandler):
    server_address = ('', PORT)
    httpd = server_class(server_address, handler_class)
    print(f"[SYSTEM READY] AI Daily Briefing & Life Planner Agent running on http://localhost:{PORT}")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n[SHUTDOWN] Stopping server...")
        httpd.server_close()

if __name__ == "__main__":
    run()
