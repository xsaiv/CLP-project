// =========================================================
// HISTORY - API CONFIGURATION
// =========================================================

const API_BASE_URL = "";



// =========================================================
// HISTORY - DOM ELEMENTS
// =========================================================

const historyList =
    document.getElementById("history-list");

const historyLoading =
    document.getElementById("history-loading");

const historyEmpty =
    document.getElementById("history-empty");

const historyMessage =
    document.getElementById("history-message");

const historyCount =
    document.getElementById("history-count");

const historySearch =
    document.getElementById("history-search");

const riskFilter =
    document.getElementById("risk-filter");

const historyExportButton =
    document.getElementById(
        "history-export-button"
    );

const historyExportMenu =
    document.getElementById(
        "history-export-menu"
    );

const exportHistoryPdf =
    document.getElementById(
        "export-history-pdf"
    );

const exportHistoryCsv =
    document.getElementById(
        "export-history-csv"
    );

const exportHistoryJson =
    document.getElementById(
        "export-history-json"
    );

// =========================================================
// HISTORY - STATE
// =========================================================

// Stores all analysis records loaded from the backend.
let analysisHistory = [];



// =========================================================
// HISTORY - HELPER FUNCTIONS
// =========================================================


// Convert text into safe HTML before displaying it.
function escapeHtml(value) {

    const div =
        document.createElement("div");

    div.textContent =
        value ?? "";

    return div.innerHTML;
}


// Format database timestamps into readable date and time.
function formatTimestamp(timestamp) {

    if (!timestamp) {
        return "Unknown time";
    }

    const date =
        new Date(timestamp);

    return date.toLocaleString(
        undefined,
        {
            year: "numeric",
            month: "short",
            day: "numeric",
            hour: "2-digit",
            minute: "2-digit"
        }
    );
}


// Return the correct CSS class for each risk level.
function getRiskClass(riskLevel) {

    switch (
        String(riskLevel).toLowerCase()
    ) {

        case "low":
            return "risk-low";

        case "medium":
            return "risk-medium";

        case "high":
            return "risk-high";

        case "critical":
            return "risk-critical";

        default:
            return "";
    }
}

// Convert one analysis record into a cleaner
// export-friendly structure.
function prepareExportRecord(record, index) {

    return {
        number: index + 1,

        url: record.url,

        timestamp:
            record.timestamp,

        ml_score:
            record.ml_score,

        ml_score_percent:
            record.ml_score_percent,

        ml_classification:
            record.ml_classification,

        rule_score:
            record.rule_score,

        rule_findings:
            Array.isArray(record.rule_findings)
                ? record.rule_findings
                : [],

        threat_intel_status:
            record.threat_intel_status,

        ti_score:
            record.ti_score,

        phishtank_target:
            record.phishtank_target
                ?? "Not available",

        risk_score:
            record.risk_score,

        risk_level:
            record.risk_level,

        recommended_action:
            record.recommended_action
    };
}

// Create and download a file in the browser.
function downloadFile(
    content,
    fileName,
    mimeType
) {

    const blob =
        new Blob(
            [content],
            {
                type: mimeType
            }
        );

    const url =
        URL.createObjectURL(blob);

    const link =
        document.createElement("a");

    link.href = url;

    link.download =
        fileName;

    document.body.appendChild(link);

    link.click();

    document.body.removeChild(link);

    URL.revokeObjectURL(url);
}

// Export all loaded History records as JSON.
function exportHistoryAsJson() {

    if (analysisHistory.length === 0) {

        historyMessage.textContent =
            "There are no analysis records to export.";

        return;
    }


    const exportData =
        analysisHistory.map(
            prepareExportRecord
        );


    const json =
        JSON.stringify(
            exportData,
            null,
            2
        );


    downloadFile(
        json,
        "phishguard-history.json",
        "application/json"
    );
}

// Escape values so commas, quotes, and line breaks
// do not break the CSV structure.
function escapeCsvValue(value) {

    const text =
        Array.isArray(value)
            ? value.join("; ")
            : String(value ?? "");


    return (
        '"' +
        text.replaceAll(
            '"',
            '""'
        ) +
        '"'
    );
}

// Export all loaded History records as CSV.
function exportHistoryAsCsv() {

    if (analysisHistory.length === 0) {

        historyMessage.textContent =
            "There are no analysis records to export.";

        return;
    }


    const headers = [
        "#",
        "URL",
        "Timestamp",
        "ML Score",
        "ML Score Percent",
        "ML Classification",
        "Rule Score",
        "Rule Findings",
        "Threat Intelligence Status",
        "TI Score",
        "PhishTank Target Category",
        "Risk Score",
        "Risk Level",
        "Recommended Action"
    ];


    const rows =
        analysisHistory.map(
            (record, index) => {

                const prepared =
                    prepareExportRecord(
		        record,
                        index
                    );


                return [
                    prepared.number,
                    prepared.url,
                    prepared.timestamp,
                    prepared.ml_score,
                    prepared.ml_score_percent,
                    prepared.ml_classification,
                    prepared.rule_score,
                    prepared.rule_findings,
                    prepared.threat_intel_status,
                    prepared.ti_score,
                    prepared.phishtank_target,
                    prepared.risk_score,
                    prepared.risk_level,
                    prepared.recommended_action
                ]
                    .map(escapeCsvValue)
                    .join(",");
            }
        );


    const csv =
        [
            headers
                .map(escapeCsvValue)
                .join(","),

            ...rows
        ]
            .join("\n");


    downloadFile(
        csv,
        "phishguard-history.csv",
        "text/csv;charset=utf-8"
    );
}

// Export analysis History as a readable PDF report.
function exportHistoryAsPdf() {

    if (analysisHistory.length === 0) {

        historyMessage.textContent =
            "There are no analysis records to export.";

        return;
    }


    const {
        jsPDF
    } = window.jspdf;


    const doc =
        new jsPDF(
            {
                orientation: "landscape",
                unit: "mm",
                format: "a4"
            }
        );


    // Report title.
    doc.setFontSize(18);

    doc.text(
        "PhishGuard Analysis History",
        14,
        16
    );


    // Generated timestamp.
    doc.setFontSize(9);

    doc.text(
        `Generated: ${new Date().toLocaleString()}`,
        14,
        23
    );


    // Total records.
    doc.text(
        `Total Records: ${analysisHistory.length}`,
        14,
        28
    );


    const tableRows =
        analysisHistory.map(
            (record, index) => [

                index + 1,

                record.url,

                formatTimestamp(
                    record.timestamp
                ),

                `${Number(
                    record.ml_score_percent
                ).toFixed(2)}%`,

                record.ml_classification,

                Number(
                    record.rule_score
                ).toFixed(0),

                record.threat_intel_status,

                Number(
                    record.ti_score
                ).toFixed(0),

                Number(
                    record.risk_score
                ).toFixed(2),

                record.risk_level
            ]
        );


    doc.autoTable({

        startY: 34,

        head: [
            [
                "#",
                "URL",
                "Date & Time",
                "ML Score",
                "ML Result",
                "Rule",
                "TI Status",
                "TI",
                "Risk",
                "Level"
            ]
        ],

        body: tableRows,

        styles: {

            fontSize: 7,

            cellPadding: 2,

            overflow: "linebreak"
        },

        headStyles: {

            fillColor: [
                12,
                34,
                51
            ],

            textColor: [
                248,
                250,
                252
            ]
        },

        columnStyles: {

            0: {
                cellWidth: 10
            },

            1: {
                cellWidth: 60
            },

            2: {
                cellWidth: 35
            },

            3: {
                cellWidth: 20
            },

            4: {
                cellWidth: 25
            },

            5: {
                cellWidth: 15
            },

            6: {
                cellWidth: 30
            },

            7: {
                cellWidth: 15
            },

            8: {
                cellWidth: 18
            },

            9: {
                cellWidth: 20
            }
        }

    });


    doc.save(
        "phishguard-history.pdf"
    );
}


// =========================================================
// HISTORY - RULE FINDINGS
// =========================================================


// Create the rule findings section for one analysis record.
function createRuleFindings(findings) {

    if (
        !Array.isArray(findings) ||
        findings.length === 0
    ) {

        return `
            <p class="history-no-findings">
                No suspicious rules triggered.
            </p>
        `;
    }

    return `
        <ul class="history-rule-list">
            ${findings
                .map(
                    finding =>
                        `<li>${escapeHtml(finding)}</li>`
                )
                .join("")}
        </ul>
    `;
}



// =========================================================
// HISTORY - CREATE HISTORY CARD
// =========================================================


// Build the HTML for one saved analysis record.
function createHistoryCard(record, index) {

    const riskClass =
        getRiskClass(record.risk_level);

    const target =
        record.phishtank_target
            ? escapeHtml(record.phishtank_target)
            : "Not available";

    return `
        <article class="history-card">

            <div class="history-card-header">

                <div class="history-url-section">

                    <span class="history-id">
                        Analysis #${index + 1}
                    </span>

                    <h2 class="history-url">
                        ${escapeHtml(record.url)}
                    </h2>

                    <p class="history-timestamp">
                        ${formatTimestamp(record.timestamp)}
                    </p>

                </div>


                <span class="history-risk-badge ${riskClass}">
                    ${escapeHtml(record.risk_level)}
                </span>

            </div>


            <div class="history-summary-grid">

                <div class="history-stat">
                    <span>Risk Score</span>

                    <strong>
                        ${Number(record.risk_score).toFixed(2)}
                    </strong>
                </div>


                <div class="history-stat">
                    <span>ML Score</span>

                    <strong>
                        ${Number(
                            record.ml_score_percent
                        ).toFixed(2)}%
                    </strong>
                </div>


                <div class="history-stat">
                    <span>ML Classification</span>

                    <strong>
                        ${escapeHtml(
                            record.ml_classification
                        )}
                    </strong>
                </div>


                <div class="history-stat">
                    <span>Rule Score</span>

                    <strong>
                        ${Number(record.rule_score).toFixed(0)}
                    </strong>
                </div>


                <div class="history-stat">
                    <span>Threat Intelligence</span>

                    <strong>
                        ${escapeHtml(
                            record.threat_intel_status
                        )}
                    </strong>
                </div>


                <div class="history-stat">
                    <span>TI Score</span>

                    <strong>
                        ${Number(record.ti_score).toFixed(0)}
                    </strong>
                </div>

            </div>


            <details class="history-details">

                <summary>
                    View Analysis Details
                </summary>


                <div class="history-details-content">

                    <div class="history-detail-block">

                        <h3>
                            Rule Findings
                        </h3>

                        ${createRuleFindings(
                            record.rule_findings
                        )}

                    </div>


                    <div class="history-detail-block">

                        <h3>
                            PhishTank Target Category
                        </h3>

                        <p>
                            ${target}
                        </p>

                    </div>


                    <div class="history-detail-block history-recommendation">

                        <h3>
                            Recommended Action
                        </h3>

                        <p>
                            ${escapeHtml(
                                record.recommended_action
                            )}
                        </p>

                    </div>

                </div>

            </details>

        </article>
    `;
}



// =========================================================
// HISTORY - RENDER RECORDS
// =========================================================


// Display the provided analysis records on the page.
function renderHistory(records) {

    historyList.innerHTML = "";

    if (records.length === 0) {

        historyEmpty.hidden = false;

        return;
    }

    historyEmpty.hidden = true;

    historyList.innerHTML =
        records
            .map(createHistoryCard)
            .join("");
}



// =========================================================
// HISTORY - SEARCH AND RISK FILTERING
// =========================================================


// Filter records using the search box and selected risk level.
function filterHistory() {

    const searchValue =
        historySearch.value
            .trim()
            .toLowerCase();

    const selectedRisk =
        riskFilter.value;


    const filtered =
        analysisHistory.filter(
            record => {

                const matchesSearch =
                    record.url
                        .toLowerCase()
                        .includes(searchValue);

                const matchesRisk =
                    selectedRisk === "all" ||
                    record.risk_level === selectedRisk;

                return (
                    matchesSearch &&
                    matchesRisk
                );
            }
        );


    renderHistory(filtered);
}



// =========================================================
// HISTORY - LOAD DATA FROM FASTAPI
// =========================================================


// Request saved analysis history from the backend.
async function loadHistory() {

    historyLoading.hidden = false;

    historyEmpty.hidden = true;

    historyMessage.textContent = "";

    try {

        const response =
            await fetch(
                `${API_BASE_URL}/history?limit=100`,
                {
                    headers: 
                        getAuthHeaders()
                }
            );

        if (
            response.status === 401 ||
            response.status === 403
        ) {

            clearAuthToken();

            window.location.href =
                "account.html";

            return;
        }


        // Stop if the backend returns an unsuccessful response.
        if (!response.ok) {

            throw new Error(
                `HTTP ${response.status}`
            );
        }


        // Convert the FastAPI response to JavaScript data.
        const data =
            await response.json();


        analysisHistory =
            Array.isArray(data)
                ? data
                : [];


        // Update the total number of saved analyses.
        historyCount.textContent =
            analysisHistory.length;


        // Display all loaded records.
        renderHistory(
            analysisHistory
        );

    } catch (error) {

        console.error(
            "History loading error:",
            error
        );


        historyMessage.textContent =
            "Unable to load analysis history. " +
            "Make sure the PhishGuard backend is running.";

    } finally {

        // Hide loading state whether loading succeeds or fails.
        historyLoading.hidden = true;

    }
}



// =========================================================
// HISTORY - EVENT LISTENERS
// =========================================================


// Filter while the user types in the search box.
historySearch.addEventListener(
    "input",
    filterHistory
);


// Filter whenever the selected risk level changes.
riskFilter.addEventListener(
    "change",
    filterHistory
);

// Open or close the export menu.
historyExportButton.addEventListener(
    "click",
    () => {

        historyExportMenu.hidden =
            !historyExportMenu.hidden;
    }
);

exportHistoryPdf.addEventListener(
    "click",
    () => {

        exportHistoryAsPdf();

        historyExportMenu.hidden = true;
    }
);


exportHistoryCsv.addEventListener(
    "click",
    () => {

        exportHistoryAsCsv();

        historyExportMenu.hidden = true;
    }
);


exportHistoryJson.addEventListener(
    "click",
    () => {

        exportHistoryAsJson();

        historyExportMenu.hidden = true;
    }
);

document.addEventListener(
    "click",
    event => {

        const clickedInsideExport =
            event.target.closest(
                ".history-export"
            );


        if (!clickedInsideExport) {

            historyExportMenu.hidden = true;
        }
    }
);



// =========================================================
// HISTORY - INITIAL LOAD
// =========================================================


// Load saved analyses automatically when the page opens.
loadHistory();
