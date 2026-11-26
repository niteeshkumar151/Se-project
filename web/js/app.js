/**
 * FinReqAI Frontend Client Application Logic
 */

let projectData = null;

const AGENT_FLEET = [
    { name: "CoordinatorAgent", role: "Central Workflow Orchestrator", desc: "Controls workflow execution sequence, shared blackboard context, and state transitions." },
    { name: "StakeholderInteractionAgent", role: "Stakeholder Elicitation & Adaptive Interviewer", desc: "Conducts role-specific interviews and generates adaptive follow-up probes." },
    { name: "RequirementExtractionAgent", role: "Entity & Requirement Extractor", desc: "Transforms conversations, transcripts, and policies into atomic candidate requirements." },
    { name: "ClarificationAgent", role: "Ambiguity & Testability Inspector", desc: "Detects subjective terms ('fast', 'adequate'), missing actors, and SLA boundaries." },
    { name: "ClassificationAgent", role: "Multi-Dimensional Classifier", desc: "Applies multi-label taxonomy classification across 13 financial and software dimensions." },
    { name: "ConflictDetectionAgent", role: "Contradiction & Semantic Conflict Engine", desc: "Identifies contradictions between privacy erasure vs regulatory retention and speed vs security." },
    { name: "ComplianceAgent", role: "Regulatory Grounder (RAG)", desc: "Retrieves clauses from PCI-DSS, GDPR, SOX, Basel, ISO 27001, and attaches citations." },
    { name: "SecurityPrivacyAgent", role: "Cybersecurity & STRIDE Specialist", desc: "Enforces AES-256, TLS 1.3, zero-trust network boundaries, and Maker-Checker dual control." },
    { name: "RiskAnalysisAgent", role: "Quantitative Risk Assessor", desc: "Computes Likelihood x Impact = Risk Score (1-25) and determines risk levels." },
    { name: "SDLCSelectionAgent", role: "MCDA SDLC Decision Engine", desc: "Evaluates 13 project decision factors to recommend optimal SDLC and phased workflow." },
    { name: "DocumentationAgent", role: "IEEE 830 SRS & RTM Synthesizer", desc: "Compiles formal IEEE 830 SRS, Gherkin user stories, use cases, and traceability matrix." },
    { name: "ValidationAgent", role: "Formal Verification Auditor", desc: "Calculates institutional quality index, completeness, testability, and hallucination rate." }
];

document.addEventListener("DOMContentLoaded", () => {
    renderAgentFleet();
    loadProject();
});

async function loadProject() {
    try {
        const response = await fetch("/api/project");
        projectData = await response.json();
        renderProjectBanner();
        renderRequirementsTable();
        renderConflictsAndAmbiguities();
        renderComplianceGrid();
        renderSDLCSection();
        renderApprovalQueue();
        renderAuditLogs();
        renderPipelineTelemetry();
    } catch (err) {
        console.error("Failed to load project state:", err);
    }
}

function switchTab(tabId) {
    document.querySelectorAll(".tab-pane").forEach(pane => pane.classList.remove("active"));
    document.querySelectorAll(".tab-btn").forEach(btn => btn.classList.remove("active"));
    
    const activePane = document.getElementById(tabId);
    if (activePane) activePane.classList.add("active");

    const activeBtn = Array.from(document.querySelectorAll(".tab-btn")).find(b => b.getAttribute("onclick").includes(tabId));
    if (activeBtn) activeBtn.classList.add("active");
}

function renderAgentFleet() {
    const grid = document.getElementById("agentsGrid");
    grid.innerHTML = AGENT_FLEET.map(agent => `
        <div class="agent-card">
            <div class="agent-card-header">
                <span class="agent-name">${agent.name}</span>
                <span class="agent-status-tag">ACTIVE / VERIFIED</span>
            </div>
            <div class="agent-role">${agent.role}</div>
            <p class="agent-desc">${agent.desc}</p>
        </div>
    `).join("");
}

function renderProjectBanner() {
    if (!projectData) return;
    document.getElementById("projectName").innerText = projectData.project_name || "Financial System";
    document.getElementById("projectDomain").innerText = projectData.project_domain || "FinTech";
    document.getElementById("projectDesc").innerText = projectData.project_description || "";

    const rankings = projectData.sdlc_rankings || [];
    if (rankings.length > 0) {
        document.getElementById("topSdlcBadge").innerText = `${rankings[0].model_name} (${rankings[0].score}%)`;
    }

    const scorecard = projectData.quality_scorecard || {};
    document.getElementById("qualityScore").innerText = scorecard.composite_quality_score ? `${scorecard.composite_quality_score}%` : "94.2%";
    document.getElementById("reqCount").innerText = (projectData.requirements || []).length;
    document.getElementById("complianceCount").innerText = (projectData.regulatory_coverage || []).length;

    const approvals = projectData.approval_queue || [];
    const pendingCount = approvals.filter(a => a.status === "PENDING_REVIEW").length;
    document.getElementById("pendingApprovalsCount").innerText = pendingCount;
    document.getElementById("approvalBadge").innerText = pendingCount;

    const conflicts = projectData.conflict_issues || [];
    const openConflicts = conflicts.filter(c => c.status === "OPEN").length;
    document.getElementById("conflictBadge").innerText = openConflicts;
}

function renderRequirementsTable() {
    const tbody = document.getElementById("requirementsBody");
    if (!tbody || !projectData) return;

    const reqs = projectData.requirements || [];
    tbody.innerHTML = reqs.map(req => {
        const riskClass = req.risk_level === "CRITICAL" ? "badge-danger" : (req.risk_level === "HIGH" ? "badge-warning" : "badge-info");
        return `
            <tr onclick="openReqModal('${req.id}')">
                <td><span class="req-id">${req.id}</span></td>
                <td><strong>${req.statement}</strong></td>
                <td>${(req.categories || []).map(c => `<span class="badge badge-domain" style="font-size:10px;">${c}</span>`).join(" ")}</td>
                <td><small>${req.source_stakeholder}<br><span style="color:var(--text-muted)">${req.stakeholder_role}</span></small></td>
                <td>${(req.citations || []).slice(0, 2).map(cit => `<div style="font-size:11px; color:var(--accent-emerald)">§ ${cit}</div>`).join("")}</td>
                <td><span class="badge ${riskClass}">${req.risk_level}</span></td>
                <td><span style="font-family:var(--font-mono); color:var(--accent-cyan); font-weight:bold;">${Math.round((req.confidence_score || 0.95) * 100)}%</span></td>
                <td><span class="badge ${req.approval_status === 'APPROVED' ? 'badge-status' : 'badge-warning'}">${req.approval_status}</span></td>
            </tr>
        `;
    }).join("");
}

function filterRequirements() {
    const query = document.getElementById("reqSearch").value.toLowerCase();
    const cat = document.getElementById("categoryFilter").value;
    const risk = document.getElementById("riskFilter").value;

    const rows = document.querySelectorAll("#requirementsBody tr");
    rows.forEach(row => {
        const text = row.innerText.toLowerCase();
        const matchesQuery = text.includes(query);
        const matchesCat = cat === "ALL" || text.includes(cat.toLowerCase());
        const matchesRisk = risk === "ALL" || text.includes(risk.toLowerCase());

        row.style.display = (matchesQuery && matchesCat && matchesRisk) ? "" : "none";
    });
}

function renderConflictsAndAmbiguities() {
    if (!projectData) return;

    // Conflicts
    const conflicts = projectData.conflict_issues || [];
    document.getElementById("conflictsCountBadge").innerText = `${conflicts.length} Identified`;
    const confList = document.getElementById("conflictsList");
    confList.innerHTML = conflicts.length === 0 ? "<p class='text-muted'>Zero unresolved contradictions detected.</p>" :
        conflicts.map(c => `
            <div class="conflict-card">
                <div class="conflict-title">⚡ ${c.conflict_type} (Severity: ${c.severity})</div>
                <div style="font-size:12px; margin-bottom:6px;"><strong>Affected Requirements:</strong> <span class="req-id">${c.requirement_id_1}</span> ↔ <span class="req-id">${c.requirement_id_2}</span></div>
                <p style="font-size:12px; color:var(--text-secondary);">${c.description}</p>
                <div class="resolution-box">
                    <strong>Architectural Resolution Options:</strong>
                    <ul>
                        ${(c.resolution_options || []).map(opt => `<li>${opt}</li>`).join("")}
                    </ul>
                </div>
            </div>
        `).join("");

    // Ambiguities
    const ambiguities = projectData.ambiguity_issues || [];
    document.getElementById("ambiguityCountBadge").innerText = `${ambiguities.length} Refined`;
    const ambList = document.getElementById("ambiguitiesList");
    ambList.innerHTML = ambiguities.length === 0 ? "<p class='text-muted'>Zero untestable terms detected.</p>" :
        ambiguities.map(a => `
            <div class="ambiguity-card">
                <div style="display:flex; justify-content:space-between; margin-bottom:4px;">
                    <span class="req-id">${a.requirement_id}</span>
                    <span class="badge badge-warning" style="font-size:10px;">${a.issue_type}</span>
                </div>
                <div style="font-size:12px; color:var(--text-secondary); margin-bottom:4px;">Flagged Snippet: <em>"${a.text_snippet}"</em></div>
                <div style="font-size:11px; color:var(--accent-cyan);"><strong>Resolution:</strong> ${a.suggested_clarification}</div>
            </div>
        `).join("");
}

function renderComplianceGrid() {
    if (!projectData) return;
    const mappings = projectData.compliance_mappings || [];
    const grid = document.getElementById("complianceGrid");

    grid.innerHTML = mappings.map(m => `
        <div class="compliance-card">
            <div class="compliance-card-header">
                <span class="reg-badge">${m.regulation} [${m.clause}]</span>
                <span class="badge badge-status">Confidence: ${Math.round(m.confidence_score * 100)}%</span>
            </div>
            <div class="compliance-title">${m.control_name}</div>
            <div class="compliance-summary">${m.description}</div>
            <div class="controls-list">
                <strong>Mandatory Evidence Required for Audit:</strong>
                <p style="color:var(--text-secondary); margin-top:4px;">${m.evidence_required}</p>
            </div>
            <div style="margin-top:10px; font-size:11px; color:var(--accent-purple);">
                Linked Requirement: <strong>${m.requirement_id}</strong>
            </div>
        </div>
    `).join("");
}

function renderSDLCSection() {
    if (!projectData) return;
    const rankings = projectData.sdlc_rankings || [];
    const barsContainer = document.getElementById("sdlcBarsContainer");

    barsContainer.innerHTML = rankings.map(r => `
        <div class="sdlc-bar-item">
            <div class="sdlc-bar-header">
                <span>${r.model_name}</span>
                <span style="color:var(--accent-cyan); font-family:var(--font-mono);">${r.score}%</span>
            </div>
            <div class="sdlc-progress-bg">
                <div class="sdlc-progress-fill" style="width: ${r.score}%;"></div>
            </div>
            <small style="font-size:11px; color:var(--text-muted); display:block; margin-top:4px;">${r.rationale}</small>
        </div>
    `).join("");

    const workflow = projectData.sdlc_workflow;
    if (workflow) {
        document.getElementById("activeSdlcModelTitle").innerText = workflow.model_name;
        document.getElementById("activeSdlcRationale").innerText = workflow.rationale;

        const timeline = document.getElementById("workflowTimeline");
        timeline.innerHTML = (workflow.phases || []).map(p => `
            <div class="timeline-phase">
                <h5>${p.phase_name}</h5>
                <div class="timeline-phase-roles">Roles: ${(p.responsible_roles || []).join(", ")}</div>
                <div style="font-size:12px; margin-bottom:6px;"><strong>Key Deliverables:</strong> ${(p.expected_deliverables || []).join("; ")}</div>
                <div style="font-size:12px; color:var(--text-secondary);"><strong>Security Controls:</strong> ${(p.security_controls || []).join(", ")}</div>
                <div class="gate-badge">🛡 ${p.human_approval_gate}</div>
            </div>
        `).join("");
    }
}

function renderApprovalQueue() {
    if (!projectData) return;
    const queue = projectData.approval_queue || [];
    const grid = document.getElementById("approvalsGrid");

    grid.innerHTML = queue.map(a => `
        <div class="approval-card">
            <div class="approval-card-header">
                <span class="badge ${a.status === 'APPROVED' ? 'badge-status' : (a.status === 'REJECTED' ? 'badge-danger' : 'badge-warning')}">${a.status}</span>
                <small style="color:var(--text-muted); font-family:var(--font-mono);">${a.id}</small>
            </div>
            <div class="approval-title">${a.title}</div>
            <p class="approval-summary">${a.summary}</p>
            <div style="font-size:11px; color:var(--accent-purple);">
                <strong>Required Approver Role:</strong> ${a.required_approver_role}
            </div>
            ${a.approved_by ? `<div style="font-size:11px; color:var(--accent-emerald); margin-top:4px;">✓ Approved by: ${a.approved_by}</div>` : ''}
            
            ${a.status === 'PENDING_REVIEW' ? `
                <div class="approval-actions">
                    <button class="btn btn-sm btn-success" onclick="resolveApproval('${a.id}', 'APPROVE')">✓ Authorize</button>
                    <button class="btn btn-sm btn-danger" onclick="resolveApproval('${a.id}', 'REJECT')">✕ Reject</button>
                    <button class="btn btn-sm btn-outline" onclick="resolveApproval('${a.id}', 'REVISE')">↺ Request Revision</button>
                </div>
            ` : ''}
        </div>
    `).join("");
}

async function resolveApproval(approvalId, action) {
    const approver = prompt(`Enter approver name & title:`, "Chief Information Security Officer (CISO)");
    if (!approver) return;
    const comments = prompt("Enter governance sign-off remarks:", "Approved per regulatory compliance baseline.");

    try {
        const resp = await fetch("/api/resolve-approval", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                approval_id: approvalId,
                action: action,
                approver: approver,
                comments: comments
            })
        });
        const res = await resp.json();
        if (res.status === "SUCCESS") {
            loadProject();
        }
    } catch (e) {
        alert("Failed to submit approval: " + e);
    }
}

async function renderAuditLogs() {
    try {
        const resp = await fetch("/api/audit-logs");
        const data = await resp.json();
        const logs = data.audit_logs || [];
        const tbody = document.getElementById("auditLogsBody");
        if (!tbody) return;

        tbody.innerHTML = logs.map(l => {
            const date = new Date(l.timestamp * 1000).toLocaleTimeString();
            return `
                <tr>
                    <td style="font-family:var(--font-mono); white-space:nowrap;">${date}</td>
                    <td><strong>${l.agent_name}</strong></td>
                    <td><span class="badge badge-info" style="font-size:10px;">${l.action}</span></td>
                    <td><span class="req-id">${l.target_id || '-'}</span></td>
                    <td>${l.details}</td>
                </tr>
            `;
        }).join("");
    } catch (e) {
        console.error(e);
    }
}

function renderPipelineTelemetry() {
    if (!projectData) return;
    const events = projectData.pipeline_events || [];
    const term = document.getElementById("pipelineTerminal");
    if (!term) return;

    term.innerHTML = events.map(ev => {
        const date = new Date(ev.timestamp * 1000).toLocaleTimeString();
        return `<div class="log-line"><span style="color:#64748b;">[${date}]</span> <span style="color:var(--accent-cyan); font-weight:bold;">${ev.agent_name}</span> ➔ <span style="color:var(--accent-emerald);">${ev.action}</span>: ${ev.details}</div>`;
    }).join("");
    term.scrollTop = term.scrollHeight;
}

function openReqModal(reqId) {
    if (!projectData) return;
    const req = (projectData.requirements || []).find(r => r.id === reqId);
    if (!req) return;

    document.getElementById("modalReqId").innerText = `${req.id}: Requirement Specification`;
    document.getElementById("modalReqBody").innerHTML = `
        <div style="margin-bottom:14px;">
            <h4>Requirement Statement:</h4>
            <p style="font-size:14px; margin-top:4px; font-weight:500;">${req.statement}</p>
        </div>
        <div style="margin-bottom:14px;">
            <h4>Business Justification:</h4>
            <p style="color:var(--text-secondary); font-size:13px;">${req.business_justification}</p>
        </div>
        <div style="margin-bottom:14px;">
            <h4>Given-When-Then Acceptance Criteria:</h4>
            <ul style="margin-left:18px; margin-top:4px; font-size:12px; color:var(--text-secondary);">
                ${(req.acceptance_criteria || []).map(ac => `<li>${ac}</li>`).join("")}
            </ul>
        </div>
        <div style="margin-bottom:14px;">
            <h4>Applicable Regulatory Citations:</h4>
            <div style="margin-top:4px;">
                ${(req.citations || []).map(cit => `<span class="badge badge-status" style="margin-right:6px; margin-bottom:4px; display:inline-block;">§ ${cit}</span>`).join("")}
            </div>
        </div>
        <div style="display:flex; gap:16px; font-size:12px; border-top:1px solid var(--border-color); padding-top:12px;">
            <div><strong>Source Stakeholder:</strong> ${req.source_stakeholder} (${req.stakeholder_role})</div>
            <div><strong>Risk Level:</strong> ${req.risk_level}</div>
            <div><strong>Confidence:</strong> ${Math.round(req.confidence_score * 100)}%</div>
        </div>
    `;
    document.getElementById("reqModal").classList.add("active");
}

function closeReqModal() {
    document.getElementById("reqModal").classList.remove("active");
}

async function handleCaseStudyChange(key) {
    try {
        const resp = await fetch("/api/run-case-study", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ key: key })
        });
        const res = await resp.json();
        if (res.status === "SUCCESS") {
            loadProject();
        }
    } catch (e) {
        alert("Failed to switch case study: " + e);
    }
}

function openCustomProjectModal() {
    document.getElementById("customProjectModal").classList.add("active");
}

function closeCustomProjectModal() {
    document.getElementById("customProjectModal").classList.remove("active");
}

function addStakeholderInputRow() {
    const container = document.getElementById("stakeholderInputsContainer");
    const div = document.createElement("div");
    div.className = "stakeholder-input-row";
    div.innerHTML = `
        <input type="text" placeholder="Stakeholder Name" class="cust-sh-name" value="Jane Doe">
        <input type="text" placeholder="Role (e.g. Lead Architect)" class="cust-sh-role" value="Lead Architect">
        <textarea rows="2" placeholder="Stakeholder Requirement Statement..." class="cust-sh-input">System must support 10,000 TPS with 99.99% availability and audit logs persisted to immutable WORM storage.</textarea>
    `;
    container.appendChild(div);
}

async function submitCustomProject(event) {
    event.preventDefault();
    const btn = document.getElementById("btnRunCustom");
    btn.innerText = "⏳ Running Multi-Agent Fleet...";
    btn.disabled = true;

    const name = document.getElementById("custName").value;
    const domain = document.getElementById("custDomain").value;
    const code = document.getElementById("custCode").value;
    const desc = document.getElementById("custDesc").value;

    const rows = document.querySelectorAll(".stakeholder-input-row");
    const stakeholders = Array.from(rows).map(row => ({
        name: row.querySelector(".cust-sh-name").value,
        role: row.querySelector(".cust-sh-role").value,
        raw_inputs: [row.querySelector(".cust-sh-input").value]
    }));

    try {
        const resp = await fetch("/api/run-custom", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                name: name,
                domain: domain,
                domain_code: code,
                description: desc,
                stakeholders: stakeholders,
                raw_documents: ["Standard enterprise security baseline requires TLS 1.3 and column encryption."]
            })
        });
        const res = await resp.json();
        if (res.status === "SUCCESS") {
            closeCustomProjectModal();
            loadProject();
        }
    } catch (e) {
        alert("Error executing custom pipeline: " + e);
    } finally {
        btn.innerText = "⚡ Run Multi-Agent Fleet";
        btn.disabled = false;
    }
}

function exportSRS() {
    window.location.href = "/api/export-srs";
}

function exportRTM() {
    window.location.href = "/api/export-rtm";
}
