
// ==============================
// GLOBAL VARIABLES
// ==============================

const token = sessionStorage.getItem("access_token");

let allIncidents = [];

let currentUser = null;

const incidentModal =
    document.getElementById("incidentModal");

const detailsModal =
    document.getElementById("detailsModal");

const incidentForm =
    document.getElementById("incidentForm");

const tableBody =
    document.getElementById("incidentTableBody");


function logout() {

    sessionStorage.removeItem("access_token");

    window.location.replace("/login");
}


if (!token) {

    logout();
}


// ==============================
// REUSABLE API FUNCTION
// ==============================

async function apiRequest(url, options = {}) {

    if (!token) {

        logout();

        throw new Error("Authentication required");
    }

    const response = await fetch(url, {

        ...options,

        headers: {

            "Authorization": `Bearer ${token}`,

            ...(options.body
                ? {"Content-Type": "application/json"}
                : {}),

            ...options.headers
        }
    });

    if (response.status === 401) {

        logout();

        throw new Error("Session expired");
    }

    const data = await response.json();

    if (!response.ok) {

        let message = "Request failed.";

        if (typeof data.detail === "string") {

            message = data.detail;

        } else if (Array.isArray(data.detail)) {

            message = data.detail
                .map(error => error.msg)
                .join(", ");
        }

        throw new Error(message);
    }

    return data;
}


function showMessage(id, text, type = "error") {

    const element = document.getElementById(id);

    element.textContent = text;

    element.className = `message ${type}`;
}


// ==============================
// USER PROFILE
// ==============================

async function loadProfile() {

    currentUser = await apiRequest("/auth/me");

    document.getElementById("welcome").textContent =
        `Welcome back, ${currentUser.name}!`;

    document.getElementById("sidebarName").textContent =
        currentUser.name;

    document.getElementById("sidebarRole").textContent =
        currentUser.role;

    document.getElementById("userAvatar").textContent =
        currentUser.name.charAt(0).toUpperCase();

    document.getElementById("profileName").textContent =
        currentUser.name;

    document.getElementById("profileEmail").textContent =
        currentUser.email;

    document.getElementById("profileRole").textContent =
        currentUser.role;

    document.getElementById("profileId").textContent =
        currentUser.id;
}


// ==============================
// SIDEBAR NAVIGATION
// ==============================


function changeView(view) {

    const statsSection =
        document.getElementById("statsSection");

    const incidentsSection =
        document.getElementById("incidentsSection");

    const profileSection =
        document.getElementById("profileSection");

    const analyticsSection =
        document.getElementById("analyticsSection");

    const pageTitle =
        document.getElementById("pageTitle");


    statsSection.hidden =
        view !== "overview";

    incidentsSection.hidden =
        view !== "overview" &&
        view !== "incidents";

    profileSection.hidden =
        view !== "profile";

    analyticsSection.hidden =
        view !== "analytics";


    const titles = {

        overview: "Incident Overview",

        incidents: "All Incidents",

        profile: "My Profile",

        analytics: "Analytics"

    };

    pageTitle.textContent = titles[view];


    document.querySelectorAll("[data-view]")
        .forEach(button => {

            button.classList.toggle(

                "active",

                button.dataset.view === view

            );
        });


    if (view === "analytics") {

        loadAnalytics();
    }
}
// ==============================
// SIDEBAR EVENT LISTENERS
// ==============================

document.querySelectorAll("[data-view]")
    .forEach(button => {

        button.addEventListener("click", () => {

            changeView(button.dataset.view);

        });

    });


// ==============================
// LOAD INCIDENTS
// ==============================

async function loadIncidents() {

    allIncidents = await apiRequest("/incidents/");

    allIncidents.sort((a, b) => b.id - a.id);

    updateStatistics();

    applyFilters();
}


// ==============================
// DASHBOARD STATISTICS
// ==============================

function updateStatistics() {

    const total = allIncidents.length;

    const open = allIncidents.filter(
        incident => incident.status === "Open"
    ).length;

    const resolved = allIncidents.filter(
        incident => incident.status === "Resolved"
    ).length;

    const critical = allIncidents.filter(
        incident => incident.severity === "Critical"
    ).length;

    document.getElementById("totalCount")
        .textContent = total;

    document.getElementById("openCount")
        .textContent = open;

    document.getElementById("resolvedCount")
        .textContent = resolved;

    document.getElementById("criticalCount")
        .textContent = critical;
}


// ==============================
// TABLE HELPER FUNCTIONS
// ==============================

function createCell(row, value) {

    const cell = document.createElement("td");

    cell.textContent = value ?? "—";

    row.appendChild(cell);

    return cell;
}


function createBadge(value, prefix) {

    const badge = document.createElement("span");

    badge.textContent = value;

    const className = value
        .toLowerCase()
        .replaceAll(" ", "-");

    badge.className =
        `status-badge ${prefix}-${className}`;

    return badge;
}


function createActionButton(text, handler, extraClass = "") {

    const button = document.createElement("button");

    button.type = "button";

    button.textContent = text;

    button.className = `table-btn ${extraClass}`;

    button.addEventListener("click", handler);

    return button;
}


// ==============================
// RENDER INCIDENT TABLE
// ==============================

function renderIncidents(incidents) {

    tableBody.replaceChildren();

    document.getElementById("resultCount").textContent =
        `Showing ${incidents.length} of ${allIncidents.length} incidents`;

    if (incidents.length === 0) {

        const row = document.createElement("tr");

        const cell = document.createElement("td");

        cell.colSpan = 7;

        cell.className = "empty-state";

        cell.textContent = "No incidents found.";

        row.appendChild(cell);

        tableBody.appendChild(row);

        return;
    }

    incidents.forEach(incident => {

        const row = document.createElement("tr");

        createCell(row, `#${incident.id}`);

        createCell(row, incident.title);

        createCell(row, incident.category);

        const severityCell = createCell(row, "");

        severityCell.appendChild(
            createBadge(incident.severity, "severity")
        );

        const statusCell = createCell(row, "");

        statusCell.appendChild(
            createBadge(incident.status, "status")
        );

        const createdDate = new Date(
            incident.created_at
        ).toLocaleDateString("en-IN");

        createCell(row, createdDate);

        const actionCell = createCell(row, "");

        const actions = document.createElement("div");

        actions.className = "table-actions";

        actions.appendChild(
            createActionButton(
                "View",
                () => viewIncident(incident.id)
            )
        );

        actions.appendChild(
            createActionButton(
                "Edit",
                () => editIncident(incident.id)
            )
        );

        actions.appendChild(
            createActionButton(
                "Delete",
                () => deleteIncident(incident.id),
                "delete-btn"
            )
        );

        actionCell.appendChild(actions);

        tableBody.appendChild(row);
    });
}


// ==============================
// OPEN CREATE INCIDENT FORM
// ==============================

function openCreateModal() {

    incidentForm.reset();
    resetAnalysis();
    document.getElementById("incidentId").value = "";

    document.getElementById("modalTitle").textContent =
        "Report Incident";

    document.getElementById("incidentSeverity").value =
        "Medium";

    document.getElementById("statusGroup").hidden =
        true;

    document.getElementById("saveIncidentBtn")
        .textContent = "Create Incident";

    showMessage("formMessage", "");

    incidentModal.showModal();
}


// ==============================
// CLOSE INCIDENT MODAL
// ==============================

function closeIncidentModal() {

    incidentModal.close();
}


document.getElementById("newIncidentBtn")
    .addEventListener("click", openCreateModal);

document.getElementById("reportNav")
    .addEventListener("click", openCreateModal);

document.getElementById("closeModalBtn")
    .addEventListener("click", closeIncidentModal);

document.getElementById("cancelBtn")
    .addEventListener("click", closeIncidentModal);


// ==============================
// CREATE OR UPDATE INCIDENT
// ==============================

incidentForm.addEventListener(
    "submit",
    async function(event) {

        event.preventDefault();

        const id =
            document.getElementById("incidentId").value;

        const payload = {

            title: document
                .getElementById("incidentTitle")
                .value.trim(),

            description: document
                .getElementById("incidentDescription")
                .value.trim(),

            error_log: document
                .getElementById("incidentLog")
                .value.trim() || null,

            severity: document
                .getElementById("incidentSeverity")
                .value
        };

        if (payload.title.length < 3 ||
            payload.description.length < 5) {

            showMessage(
                "formMessage",
                "Enter a valid title and description."
            );

            return;
        }

        let url = "/incidents/";

        let method = "POST";

        if (id) {

            url = `/incidents/${id}`;

            method = "PATCH";

            payload.status = document
                .getElementById("incidentStatus")
                .value;
        }

        const button =
            document.getElementById("saveIncidentBtn");

        button.disabled = true;

        button.textContent = "Saving...";

        showMessage("formMessage", "");

        try {

            await apiRequest(url, {

                method: method,

                body: JSON.stringify(payload)
            });

        } catch (error) {

            showMessage("formMessage", error.message);

            return;

        } finally {

            button.disabled = false;

            button.textContent = id
                ? "Update Incident"
                : "Create Incident";
        }

        incidentModal.close();

        changeView("overview");

        showMessage(
            "dashboardMessage",
            id
                ? "Incident updated successfully."
                : "Incident created successfully.",
            "success"
        );

        await refreshIncidents();

    }
);


// ==============================
// VIEW INCIDENT DETAILS
// ==============================

async function viewIncident(id) {

    try {

        const incident = await apiRequest(
            `/incidents/${id}`
        );

        const container =
            document.getElementById("incidentDetails");

        container.replaceChildren();

        const fields = [

            ["Incident ID", incident.id],

            ["Title", incident.title],

            ["Description", incident.description],

            ["Error Log", incident.error_log || "No log provided"],

            ["Category", incident.category],

            ["Severity", incident.severity],

            ["Status", incident.status],

            ["Reported By (User ID)", incident.user_id],

            ["Created At", incident.created_at]
        ];

        fields.forEach(([label, value]) => {

            const heading = document.createElement("p");

            heading.textContent = label;

            const content = document.createElement("pre");

            content.textContent = value;

            container.append(heading, content);
        });
        
// Load saved incident recommendations

const solutionHeading = document.createElement("h3");

solutionHeading.textContent = "Recommended Solutions";

container.appendChild(solutionHeading);


try {

    const solutions = await apiRequest(

        `/analysis/${id}/solutions`

    );


    if (solutions.length === 0) {

        const message = document.createElement("p");

        message.textContent =
            "No recommendations available.";

        container.appendChild(message);

    }


    solutions.forEach(solution => {

        const item = document.createElement("div");

        item.className = "solution-item";


        const source = document.createElement("strong");

        source.textContent = `Source: ${solution.source}`;


        const suggestion = document.createElement("p");

        suggestion.textContent = solution.suggestion;


        item.append(source, suggestion);

        container.appendChild(item);

    });


} catch (error) {

    const message = document.createElement("p");

    message.textContent =
        "Unable to load recommendations: " + error.message;

    container.appendChild(message);

}

// ==========================================
// LOAD EXISTING INCIDENT TROUBLESHOOTING
// ==========================================

const troubleshootingContainer =
    document.createElement("div");

troubleshootingContainer.className =
    "troubleshooting-result";

const loadingMessage =
    createTroubleshootingElement(
        "p",
        "",
        "Loading intelligent troubleshooting..."
    );

troubleshootingContainer.appendChild(
    loadingMessage
);

container.appendChild(
    troubleshootingContainer
);


try {

    const recommendation = await apiRequest(
        `/recommendations/${id}`
    );

    renderTroubleshooting(
        recommendation,
        troubleshootingContainer
    );

} catch (error) {

    troubleshootingContainer.textContent =
        "Unable to load troubleshooting recommendations: "
        + error.message;

}


// ==========================================
// HISTORICAL MATCHES FOR EXISTING INCIDENT
// ==========================================

const historicalContainer =
    document.createElement("div");

historicalContainer.className =
    "historical-result";

historicalContainer.textContent =
    "Searching similar historical incidents...";

container.appendChild(historicalContainer);


try {

    const historyResult = await apiRequest(
        `/history/${id}/similar`
    );

    renderHistoricalIncidents(
        historyResult,
        historicalContainer
    );

} catch (error) {

    historicalContainer.textContent =
        "Unable to retrieve historical incidents: "
        + error.message;

}

        detailsModal.showModal();

    } catch (error) {

        showMessage("dashboardMessage", error.message);
    }
}


document.getElementById("closeDetailsBtn")
    .addEventListener("click", () => {

        detailsModal.close();
    });


// ==============================
// EDIT INCIDENT
// ==============================

async function editIncident(id) {

    try {

        const incident = await apiRequest(
            `/incidents/${id}`
        );

        incidentForm.reset();
        resetAnalysis();

        document.getElementById("incidentId").value =
            incident.id;

        document.getElementById("incidentTitle").value =
            incident.title;

        document.getElementById("incidentDescription").value =
            incident.description;

        document.getElementById("incidentLog").value =
            incident.error_log || "";

        document.getElementById("incidentSeverity").value =
            incident.severity;

        document.getElementById("incidentStatus").value =
            incident.status;

        document.getElementById("statusGroup").hidden =
            false;

        document.getElementById("modalTitle").textContent =
            "Edit Incident";

        document.getElementById("saveIncidentBtn")
            .textContent = "Update Incident";

        showMessage("formMessage", "");

        incidentModal.showModal();

    } catch (error) {

        showMessage("dashboardMessage", error.message);
    }
}


// ==============================
// DELETE INCIDENT
// ==============================

async function deleteIncident(id) {

    const confirmed = window.confirm(
        `Are you sure you want to delete incident #${id}?`
    );

    if (!confirmed) {

        return;
    }

    try {

        await apiRequest(`/incidents/${id}`, {

            method: "DELETE"
        });

    } catch (error) {

        showMessage("dashboardMessage", error.message);

        return;
    }

    showMessage(
        "dashboardMessage",
        "Incident deleted successfully.",
        "success"
    );

    await refreshIncidents();
}


// ==============================
// SEARCH AND FILTER INCIDENTS
// ==============================

function applyFilters() {

    const search = document
        .getElementById("searchInput")
        .value.trim()
        .toLowerCase();

    const severity = document
        .getElementById("severityFilter")
        .value;

    const status = document
        .getElementById("statusFilter")
        .value;

    const filteredIncidents = allIncidents.filter(
        incident => {

            const searchableText = [

                incident.id,

                incident.title,

                incident.description,

                incident.category

            ].join(" ").toLowerCase();

            const matchesSearch =
                searchableText.includes(search);

            const matchesSeverity =
                severity === "" ||
                incident.severity === severity;

            const matchesStatus =
                status === "" ||
                incident.status === status;

            return (
                matchesSearch &&
                matchesSeverity &&
                matchesStatus
            );
        }
    );

    renderIncidents(filteredIncidents);
}


// ==============================
// FILTER EVENT LISTENERS
// ==============================

document.getElementById("searchInput")
    .addEventListener("input", applyFilters);

document.getElementById("severityFilter")
    .addEventListener("change", applyFilters);

document.getElementById("statusFilter")
    .addEventListener("change", applyFilters);


// ==============================
// CLEAR FILTERS
// ==============================

document.getElementById("clearFiltersBtn")
    .addEventListener("click", () => {

        document.getElementById("searchInput").value = "";

        document.getElementById("severityFilter").value = "";

        document.getElementById("statusFilter").value = "";

        applyFilters();
    });


// ==============================
// REFRESH INCIDENTS
// ==============================

async function refreshIncidents() {

    try {

        await loadIncidents();

    } catch (error) {

        showMessage(
            "dashboardMessage",
            "Unable to refresh incidents: " + error.message
        );
    }
}


// ==============================
// INTELLIGENT INCIDENT ANALYSIS
// ==============================

let latestAnalysis = null;

let analysisVersion = 0;



function resetAnalysis() {

    analysisVersion++;

    latestAnalysis = null;

    document.getElementById(
        "analysisResult"
    ).hidden = true;

    // NEW LINE
    resetTroubleshooting();
    resetHistoricalSearch();
}


// ==================================
// RENDER CATEGORY PROBABILITIES
// ==================================

function renderCategoryProbabilities(probabilities) {

    const container = document.getElementById(
        "categoryProbabilities"
    );

    // Remove previous results

    container.replaceChildren();


    // Convert object into array

    const entries = Object.entries(
        probabilities || {}
    );


    // Handle unavailable probabilities

    if (entries.length === 0) {

        const message = document.createElement("p");

        message.className = "probability-empty";

        message.textContent =
            "No ML category probabilities available.";

        container.appendChild(message);

        return;
    }


    // Sort probabilities from highest to lowest

    entries.sort((a, b) => b[1] - a[1]);


    // Create probability bars

    entries.forEach(([category, probability], index) => {

        const percentage = Math.min(
            100,
            Math.max(0, Number(probability) * 100)
        );


        const row = document.createElement("div");

        row.className = "probability-row";


        const header = document.createElement("div");

        header.className = "probability-header";


        const label = document.createElement("span");

        label.textContent = category;


        const value = document.createElement("span");

        value.className = "probability-value";

        value.textContent = percentage.toFixed(2) + "%";


        header.append(label, value);


        const track = document.createElement("div");

        track.className = "probability-track";


        const fill = document.createElement("div");

        fill.className = "probability-fill";

        fill.style.width = percentage + "%";


        // Highlight the highest ML probability

        if (index === 0) {

            fill.classList.add("top-prediction");

        }


        track.appendChild(fill);

        row.append(header, track);

        container.appendChild(row);

    });

}

function renderHybridAnalysis(result) {

    const el = id => document.getElementById(id);

    el("detectedCategory").textContent =
        result.category;

    el("recommendedSeverity").textContent =
        result.recommended_severity;

    el("suggestedSolution").textContent =
        result.suggestion;

    el("ruleCategory").textContent =
        result.rule_category;

    el("mlCategory").textContent =
        result.ml_available
            ? result.ml_category
            : "Unavailable";

    const confidence = Math.min(
        100,
        Math.max(0, Number(result.ml_confidence || 0) * 100)
    );

    el("mlConfidence").textContent =
        result.ml_available
            ? confidence.toFixed(2) + "%"
            : "N/A";

    el("mlConfidenceBar").style.width =
        result.ml_available
            ? confidence + "%"
            : "0%";

    const sources = {
        hybrid: [
            "Hybrid Classification",
            "source-hybrid"
        ],
        machine_learning: [
            "Machine Learning",
            "source-machine-learning"
        ],
        rule_based: [
            "Rule-Based Classification",
            "source-rule-based"
        ]
    };

    const [label, cssClass] =
        sources[result.source] || sources.rule_based;

    el("classificationSource").textContent = label;

    el("classificationSource").className =
        "classification-source " + cssClass;

    el("mlAvailability").textContent =
        result.ml_available
            ? "● Machine learning model available"
            : "● ML unavailable — rule-based fallback active";

    el("mlAvailability").className =
        "ml-availability " +
        (result.ml_available
            ? "ml-available"
            : "ml-unavailable");

    el("decisionReason").textContent =
        result.decision_reason;

    const keywords = el("matchedKeywords");

    keywords.replaceChildren();

    if (!result.matched_keywords.length) {

        keywords.textContent =
            "No matching rule-based keywords.";

    } else {

        result.matched_keywords.forEach(keyword => {

            const tag = document.createElement("span");

            tag.className = "keyword-tag";

            tag.textContent = keyword;

            keywords.appendChild(tag);

        });

    }

    renderCategoryProbabilities(
        result.ml_available
            ? result.probabilities
            : {}
    );

    el("analysisResult").hidden = false;

}


async function analyzeCurrentIncident() {

    const payload = {

        title: document.getElementById(
            "incidentTitle"
        ).value.trim(),

        description: document.getElementById(
            "incidentDescription"
        ).value.trim(),

        error_log: document.getElementById(
            "incidentLog"
        ).value.trim() || null

    };


    // Validate incident details

    if (
        payload.title.length < 3 ||
        payload.description.length < 5
    ) {

        showMessage(
            "formMessage",
            "Enter a valid title and description before analysis."
        );

        return;

    }


    const button = document.getElementById(
        "analyzeBtn"
    );


    // Reset previous analysis

    resetAnalysis();

    const requestVersion = analysisVersion;


    // Loading state

    button.disabled = true;

    button.textContent = "Analyzing incident...";

    showMessage("formMessage", "");


    try {

        // Reuse existing authenticated API function

        const result = await apiRequest(
            "/analysis/preview",
            {
                method: "POST",
                body: JSON.stringify(payload)
            }
        );


        // Ignore outdated analysis responses

        if (requestVersion !== analysisVersion) {

            return;

        }


        // Store latest analysis

        latestAnalysis = result;


        // Display hybrid results

        renderHybridAnalysis(result);


    } catch (error) {

        if (requestVersion === analysisVersion) {

            showMessage(
                "formMessage",
                error.message
            );

        }

    } finally {

        button.disabled = false;

        button.textContent = "✦ Analyze Incident";

    }

}


// Analyze button event listener

document.getElementById("analyzeBtn")
    .addEventListener("click", analyzeCurrentIncident);


// Apply recommended severity

document.getElementById("applySeverityBtn")
    .addEventListener("click", () => {

        if (latestAnalysis) {

            document.getElementById("incidentSeverity")
                .value = latestAnalysis.recommended_severity;

        }

    });


// Clear outdated analysis when input changes

[
    "incidentTitle",
    "incidentDescription",
    "incidentLog"

].forEach(id => {

    document.getElementById(id)
        .addEventListener("input", resetAnalysis);

});


// ==========================================
// TROUBLESHOOTING HELPER FUNCTIONS
// ==========================================

function createTroubleshootingElement(
    tag,
    className = "",
    text = ""
) {

    const element = document.createElement(tag);

    if (className) {
        element.className = className;
    }

    element.textContent = text;

    return element;
}


function createTroubleshootingCard(
    label,
    value,
    extraClass = ""
) {

    const card = createTroubleshootingElement(
        "div",
        "troubleshooting-card"
    );

    const heading = createTroubleshootingElement(
        "p",
        "troubleshooting-label",
        label
    );

    const content = createTroubleshootingElement(
        "p",
        "troubleshooting-value " + extraClass,
        value
    );

    card.append(heading, content);

    return card;
}


function createTroubleshootingList(
    heading,
    items
) {

    const section = createTroubleshootingElement(
        "section",
        "troubleshooting-section"
    );

    const title = createTroubleshootingElement(
        "h4",
        "",
        heading
    );

    const list = createTroubleshootingElement(
        "ul",
        "troubleshooting-list"
    );

    items.forEach(item => {

        const li = createTroubleshootingElement(
            "li",
            "",
            item
        );

        list.appendChild(li);

    });

    section.append(title, list);

    return section;
}


// ==========================================
// INTERACTIVE TROUBLESHOOTING CHECKLIST
// ==========================================

function createTroubleshootingChecklist(steps) {

    const section = createTroubleshootingElement(
        "section",
        "troubleshooting-section"
    );

    const heading = createTroubleshootingElement(
        "h4",
        "",
        "Troubleshooting Checklist"
    );

    const progressLabel = createTroubleshootingElement(
        "div",
        "troubleshooting-progress-label"
    );

    const progressText = createTroubleshootingElement(
        "span",
        "",
        "Progress"
    );

    const progressCount = createTroubleshootingElement(
        "span",
        "",
        `0 / ${steps.length}`
    );

    progressLabel.append(
        progressText,
        progressCount
    );

    const progressTrack = createTroubleshootingElement(
        "div",
        "troubleshooting-progress-track"
    );

    const progressFill = createTroubleshootingElement(
        "div",
        "troubleshooting-progress-fill"
    );

    progressTrack.appendChild(progressFill);

    const checklist = createTroubleshootingElement(
        "div",
        "troubleshooting-checklist"
    );

    const completionMessage = createTroubleshootingElement(
        "p",
        "troubleshooting-completion"
    );

    const checkboxes = [];


    function updateProgress() {

        const completed = checkboxes.filter(
            checkbox => checkbox.checked
        ).length;

        const percentage = steps.length
            ? (completed / steps.length) * 100
            : 0;

        progressCount.textContent =
            `${completed} / ${steps.length}`;

        progressFill.style.width =
            percentage + "%";

        if (
            steps.length > 0 &&
            completed === steps.length
        ) {

            completionMessage.textContent =
                "✓ All troubleshooting steps checked. Verify service recovery.";

        } else {

            completionMessage.textContent = "";

        }

    }


    steps.forEach(step => {

        const item = createTroubleshootingElement(
            "label",
            "troubleshooting-check-item"
        );

        const checkbox = document.createElement(
            "input"
        );

        checkbox.type = "checkbox";

        const text = createTroubleshootingElement(
            "span",
            "",
            step
        );

        checkboxes.push(checkbox);

        checkbox.addEventListener("change", () => {

            item.classList.toggle(
                "completed",
                checkbox.checked
            );

            updateProgress();

        });

        item.append(checkbox, text);

        checklist.appendChild(item);

    });


    section.append(
        heading,
        progressLabel,
        progressTrack,
        checklist,
        completionMessage
    );

    return section;
}


// ==========================================
// RENDER TROUBLESHOOTING RECOMMENDATIONS
// ==========================================

function renderTroubleshooting(result, container) {

    container.replaceChildren();

    container.classList.add(
        "troubleshooting-result"
    );


    // PANEL HEADING

    const heading = createTroubleshootingElement(
        "h3",
        "troubleshooting-title",
        "✦ Intelligent Troubleshooting"
    );

    const source = result.recommendation_source
        === "context_aware"
        ? "Context-aware recommendations"
        : "Knowledge base recommendations";

    const subtitle = createTroubleshootingElement(
        "p",
        "troubleshooting-subtitle",
        source
    );

    container.append(heading, subtitle);


    // PRIORITY AND SUPPORT TEAM

    const summary = createTroubleshootingElement(
        "div",
        "troubleshooting-summary"
    );

    summary.append(

        createTroubleshootingCard(
            "Incident Priority",
            `${result.priority} — ${result.effective_severity}`,
            `priority-${result.priority.toLowerCase()}`
        ),

        createTroubleshootingCard(
            "Suggested Support Team",
            result.assigned_team
        ),

        createTroubleshootingCard(
            "Detected Category",
            result.category
        ),

        createTroubleshootingCard(
            "Recommended Severity",
            result.recommended_severity
        )

    );

    container.appendChild(summary);


    // DETECTED ISSUES

    const issues = result.detected_issues || [];

    if (issues.length > 0) {

        container.appendChild(

            createTroubleshootingList(
                "Detected Issues",
                issues
            )

        );

    } else {

        container.appendChild(

            createTroubleshootingElement(
                "p",
                "troubleshooting-note",
                "No specific error pattern matched. General troubleshooting guidance is provided."
            )

        );

    }


    // MATCHED CONTEXT KEYWORDS

    const keywords =
        result.matched_context_keywords || [];

    if (keywords.length > 0) {

        const keywordContainer =
            createTroubleshootingElement(
                "div",
                "troubleshooting-keywords"
            );

        keywords.forEach(keyword => {

            keywordContainer.appendChild(

                createTroubleshootingElement(
                    "span",
                    "troubleshooting-keyword",
                    keyword
                )

            );

        });

        container.appendChild(keywordContainer);

    }


    // POSSIBLE CAUSES

    container.appendChild(

        createTroubleshootingList(
            "Possible Causes",
            result.possible_causes || []
        )

    );


    // INTERACTIVE CHECKLIST

    container.appendChild(

        createTroubleshootingChecklist(
            result.troubleshooting_steps || []
        )

    );


    // PREVENTIVE MEASURES

    container.appendChild(

        createTroubleshootingList(
            "Preventive Measures",
            result.preventive_measures || []
        )

    );


    // ESCALATION INFORMATION

    const escalation = createTroubleshootingElement(
        "div",
        "troubleshooting-escalation"
    );

    if (result.escalation_required) {

        escalation.classList.add("required");

    }

    if (result.priority === "P1") {

        escalation.classList.add("critical");

    }

    const escalationHeading =
        createTroubleshootingElement(
            "h4",
            "",
            result.escalation_required
                ? "⚠ Escalation Recommended"
                : "Standard Support Process"
        );

    const escalationAction =
        createTroubleshootingElement(
            "p",
            "",
            result.escalation_action
        );

    escalation.append(
        escalationHeading,
        escalationAction
    );

    container.appendChild(escalation);


    // ADVISORY NOTE

    container.appendChild(

        createTroubleshootingElement(
            "p",
            "troubleshooting-note",
            "Recommendations are advisory. Verify the root cause before applying changes. Checklist progress is temporary."
        )

    );

    container.hidden = false;
}


// ==========================================
// PREVIEW TROUBLESHOOTING RECOMMENDATIONS
// ==========================================

let recommendationVersion = 0;


function resetTroubleshooting() {

    recommendationVersion++;

    const container = document.getElementById(
        "troubleshootingResult"
    );

    container.replaceChildren();

    container.hidden = true;

    document.getElementById(
        "recommendationMessage"
    ).textContent = "";

}


async function previewTroubleshooting() {

    const button = document.getElementById(
        "getRecommendationsBtn"
    );

    const container = document.getElementById(
        "troubleshootingResult"
    );

    const message = document.getElementById(
        "recommendationMessage"
    );


    const payload = {

        title: document.getElementById(
            "incidentTitle"
        ).value.trim(),

        description: document.getElementById(
            "incidentDescription"
        ).value.trim(),

        error_log: document.getElementById(
            "incidentLog"
        ).value.trim() || null,

        severity: document.getElementById(
            "incidentSeverity"
        ).value

    };


    if (
        payload.title.length < 3 ||
        payload.description.length < 5
    ) {

        message.textContent =
            "Enter a valid incident title and description.";

        return;

    }


    resetTroubleshooting();

    const requestVersion = recommendationVersion;

    button.disabled = true;

    button.textContent =
        "Generating troubleshooting guide...";


    try {

        const result = await apiRequest(
            "/recommendations/preview",
            {
                method: "POST",
                body: JSON.stringify(payload)
            }
        );

        if (
            requestVersion !== recommendationVersion
        ) {

            return;

        }

        renderTroubleshooting(
            result,
            container
        );

    } catch (error) {

        if (
            requestVersion === recommendationVersion
        ) {

            message.textContent = error.message;

        }

    } finally {

        button.disabled = false;

        button.textContent =
            "✦ Get Troubleshooting Guide";

    }

}


// ==========================================
// TROUBLESHOOTING EVENT LISTENERS
// ==========================================

document.getElementById(
    "getRecommendationsBtn"
).addEventListener(
    "click",
    previewTroubleshooting
);


[
    "incidentTitle",
    "incidentDescription",
    "incidentLog"
].forEach(id => {

    document.getElementById(id).addEventListener(
        "input",
        resetTroubleshooting
    );

});


document.getElementById(
    "incidentSeverity"
).addEventListener(
    "change",
    resetTroubleshooting
);


document.getElementById(
    "applySeverityBtn"
).addEventListener(
    "click",
    resetTroubleshooting
);


// ==========================================
// RENDER HISTORICAL INCIDENTS
// ==========================================

function renderHistoricalIncidents(result, container) {

    container.replaceChildren();

    container.classList.add("historical-result");

    container.hidden = false;


    const heading = createTroubleshootingElement(
        "h3",
        "historical-title",
        "Similar Historical Incidents"
    );

    container.appendChild(heading);


    const incidents =
        result.similar_incidents || [];


    if (incidents.length === 0) {

        container.appendChild(

            createTroubleshootingElement(
                "p",
                "historical-empty",
                "No similar resolved incidents found."
            )

        );

        return;

    }


    container.appendChild(

        createTroubleshootingElement(
            "p",
            "historical-meta",
            `${incidents.length} similar incident(s) found.`
        )

    );


    incidents.forEach(incident => {

        const card = createTroubleshootingElement(
            "div",
            "historical-card"
        );


        const header = createTroubleshootingElement(
            "div",
            "historical-card-header"
        );


        header.append(

            createTroubleshootingElement(
                "span",
                "historical-id",
                `Incident #${incident.incident_id}`
            ),

            createTroubleshootingElement(
                "span",
                "historical-status",
                incident.status
            )

        );


        const title = createTroubleshootingElement(
            "h4",
            "historical-incident-title",
            incident.title
        );


        const meta = createTroubleshootingElement(
            "p",
            "historical-meta",
            `${incident.category} | ${incident.severity}`
        );


        const percentage = Math.min(
            100,
            Math.max(
                0,
                Number(incident.similarity_percentage)
            )
        );


        const score = createTroubleshootingElement(
            "p",
            "historical-score",
            `Text similarity: ${percentage.toFixed(2)}%`
        );


        const track = createTroubleshootingElement(
            "div",
            "historical-track"
        );


        const fill = createTroubleshootingElement(
            "div",
            "historical-fill"
        );

        fill.style.width = percentage + "%";

        track.appendChild(fill);


        card.append(
            header,
            title,
            meta,
            score,
            track
        );


        const solutions = incident.solutions || [];


        if (solutions.length === 0) {

            card.appendChild(

                createTroubleshootingElement(
                    "p",
                    "historical-empty",
                    "No saved suggestions available."
                )

            );

        } else {

            solutions.forEach(solution => {

                const solutionBox =
                    createTroubleshootingElement(
                        "div",
                        "historical-solution"
                    );


                solutionBox.append(

                    createTroubleshootingElement(
                        "strong",
                        "",
                        "Previous Saved Suggestion"
                    ),

                    createTroubleshootingElement(
                        "p",
                        "",
                        solution.suggestion
                    ),

                    createTroubleshootingElement(
                        "small",
                        "historical-meta",
                        `Source: ${solution.source}`
                    )

                );

                card.appendChild(solutionBox);

            });

        }


        container.appendChild(card);

    });


    container.appendChild(

        createTroubleshootingElement(
            "p",
            "troubleshooting-note",
            "Similarity indicates related incident text, not a verified common root cause. Previous suggestions may require further investigation."
        )

    );

}


// ==========================================
// HISTORICAL INCIDENT SEARCH
// ==========================================

let historyVersion = 0;


function resetHistoricalSearch() {

    historyVersion++;

    const container = document.getElementById(
        "historicalResult"
    );

    container.replaceChildren();

    container.hidden = true;

    document.getElementById(
        "historyMessage"
    ).textContent = "";

}


async function searchHistoricalIncidents() {

    const button = document.getElementById(
        "searchHistoryBtn"
    );

    const container = document.getElementById(
        "historicalResult"
    );

    const message = document.getElementById(
        "historyMessage"
    );


    const payload = {

        title: document.getElementById(
            "incidentTitle"
        ).value.trim(),

        description: document.getElementById(
            "incidentDescription"
        ).value.trim(),

        error_log: document.getElementById(
            "incidentLog"
        ).value.trim() || null

    };


    if (
        payload.title.length < 3 ||
        payload.description.length < 5
    ) {

        message.textContent =
            "Enter a valid title and description.";

        return;

    }


    resetHistoricalSearch();

    const requestVersion = historyVersion;


    button.disabled = true;

    button.textContent =
        "Searching historical incidents...";


    try {

        const result = await apiRequest(
            "/history/search",
            {
                method: "POST",
                body: JSON.stringify(payload)
            }
        );


        if (requestVersion !== historyVersion) {

            return;

        }


        renderHistoricalIncidents(
            result,
            container
        );


    } catch (error) {

        if (requestVersion === historyVersion) {

            message.textContent = error.message;

        }

    } finally {

        button.disabled = false;

        button.textContent =
            "Search Similar Historical Incidents";

    }

}


// ==========================================
// HISTORICAL SEARCH EVENT LISTENERS
// ==========================================

document.getElementById(
    "searchHistoryBtn"
).addEventListener(
    "click",
    searchHistoricalIncidents
);


[
    "incidentTitle",
    "incidentDescription",
    "incidentLog"
].forEach(id => {

    document.getElementById(id).addEventListener(
        "input",
        resetHistoricalSearch
    );

});

// ==============================
// INITIALIZE DASHBOARD
// ==============================

async function initializeDashboard() {

    if (!token) {

        return;
    }

    try {

        await loadProfile();

        await loadIncidents();

    } catch (error) {

        showMessage(
            "dashboardMessage",
            error.message
        );
    }
}


document.getElementById("refreshBtn")
    .addEventListener("click", refreshIncidents);


document.getElementById("logoutBtn")
    .addEventListener("click", logout);


initializeDashboard();