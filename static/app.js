// Core Client-Side Logic - DailyBrief.AI

document.addEventListener("DOMContentLoaded", () => {
    // Render current date
    const dateBadge = document.getElementById("current-date");
    const options = { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' };
    dateBadge.textContent = new Date().toLocaleDateString("en-US", options);

    // Fetch daily briefing
    fetchBriefing();
});

async function fetchBriefing() {
    try {
        const response = await fetch('/api/brief');
        if (!response.ok) throw new Error("Failed to load daily brief data.");
        
        const data = await response.json();
        
        // 1. Populate Weather Card
        document.getElementById("temp-val").textContent = data.weather.temperature;
        document.getElementById("weather-cond").textContent = `🌧️ ${data.weather.condition}`;
        document.getElementById("weather-advisory").textContent = data.weather.advisory;
        document.getElementById("outfit-rec").textContent = data.weather.recommendation.outfit;
        document.getElementById("commute-rec").textContent = data.weather.recommendation.commute_adjustment;

        // 2. Populate Timeline Schedule
        const timelineContainer = document.getElementById("timeline-container");
        timelineContainer.innerHTML = ""; // Clear loader
        
        data.schedule.forEach(block => {
            const blockEl = document.createElement("div");
            blockEl.className = `time-block priority-${block.priority}`;
            
            blockEl.innerHTML = `
                <div class="time-label">${block.time}</div>
                <div class="block-details">
                    <span class="block-type">${block.type}</span>
                    <h4>${block.details}</h4>
                </div>
            `;
            timelineContainer.appendChild(blockEl);
        });

        // 3. Populate Smart Email Digest
        const emailsContainer = document.getElementById("emails-container");
        emailsContainer.innerHTML = ""; // Clear loader
        document.getElementById("email-count").textContent = `${data.emails.length} Unread`;

        data.emails.forEach(email => {
            const emailEl = document.createElement("div");
            emailEl.className = "email-item";
            
            // Build action items list
            const actionItemsHtml = email.action_items.map(item => `<li>${item}</li>`).join("");

            emailEl.innerHTML = `
                <div class="email-header">
                    <span class="sender">${email.sender}</span>
                    <span class="priority-tag tag-${email.category}">${email.category}</span>
                </div>
                <h3 class="email-subject">${email.subject}</h3>
                <p class="email-body">${email.body}</p>
                
                <div class="ai-brief">
                    <h5>✨ AI Executive Summary</h5>
                    <p>${email.summary}</p>
                    <ul class="action-items-list">
                        ${actionItemsHtml}
                    </ul>
                </div>

                <div class="email-actions">
                    <div class="draft-box" id="draft-${email.id}">${email.draft_reply}</div>
                    <button class="btn-primary" onclick="sendResponse('${email.id}')">Send Draft Reply</button>
                </div>
            `;
            emailsContainer.appendChild(emailEl);
        });

        // 4. Populate Telemetry Info
        document.getElementById("model-name").textContent = data.agent_telemetry.engine;
        document.getElementById("loop-status").textContent = data.agent_telemetry.status;

    } catch (error) {
        console.error("Error loading daily brief:", error);
        document.getElementById("timeline-container").innerHTML = `<div class="loading-spinner">Error loading data: ${error.message}</div>`;
        document.getElementById("emails-container").innerHTML = `<div class="loading-spinner">Error loading data: ${error.message}</div>`;
    }
}

async function sendResponse(emailId) {
    const draftText = document.getElementById(`draft-${emailId}`).textContent;
    
    try {
        const response = await fetch('/api/respond', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ id: emailId, draft: draftText })
        });
        
        if (!response.ok) throw new Error("Failed to transmit draft.");
        
        const result = await response.json();
        
        // Show Sliding Success Toast
        const toast = document.getElementById("toast");
        toast.textContent = `🚀 Reply transmitted to ${emailId} successfully!`;
        toast.classList.add("show");
        
        setTimeout(() => {
            toast.classList.remove("show");
        }, 4000);

    } catch (error) {
        console.error("Error sending response:", error);
        alert(`Failed to send draft reply: ${error.message}`);
    }
}
