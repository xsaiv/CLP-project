



// =========================================================
// DASHBOARD - API CONFIGURATION
// =========================================================

const API_BASE_URL = "";



// =========================================================
// DASHBOARD - DOM ELEMENTS
// =========================================================

const dashboardLoading =
    document.getElementById("dashboard-loading");

const dashboardContent =
    document.getElementById("dashboard-content");

const dashboardMessage =
    document.getElementById("dashboard-message");

const dashboardEmpty =
    document.getElementById("dashboard-empty");

const dashboardTableWrapper =
    document.getElementById("dashboard-table-wrapper");

const totalAnalyses =
    document.getElementById("total-analyses");

const lowCount =
    document.getElementById("low-count");

const mediumCount =
    document.getElementById("medium-count");

const highCount =
    document.getElementById("high-count");

const criticalCount =
    document.getElementById("critical-count");

const recentList =
    document.getElementById("dashboard-recent-list");

const dashboardExportButton =
    document.getElementById(
        "dashboard-export-button"
    );

const dashboardExportMenu =
    document.getElementById(
        "dashboard-export-menu"
    );

const exportDashboardPdf =
    document.getElementById(
        "export-dashboard-pdf"
    );

const exportDashboardCsv =
    document.getElementById(
        "export-dashboard-csv"
    );



// =========================================================
// DASHBOARD - CHART ELEMENTS
// =========================================================

const riskDistributionCanvas =
    document.getElementById(
        "risk-distribution-chart"
    );

const classificationCanvas =
    document.getElementById(
        "classification-chart"
    );

const activityCanvas =
    document.getElementById(
        "activity-chart"
    );



// =========================================================
// DASHBOARD - CHART REFERENCES
// =========================================================

// These variables store the created Chart.js charts.
// Keeping references allows the charts to be destroyed
// before being recreated if the dashboard reloads.

let riskDistributionChart = null;

let classificationChart = null;

let activityChart = null;

// Stores the latest Dashboard data returned by FastAPI.
// Export functions use this instead of requesting the API again.
let dashboardData = null;



// =========================================================
// DASHBOARD - HELPER FUNCTIONS
// =========================================================


// Convert text into safe HTML before displaying it.
function escapeHtml(value) {

    const div =
        document.createElement("div");

    div.textContent =
        value ?? "";

    return div.innerHTML;
}


// Format the timestamp returned by FastAPI.
function formatTimestamp(timestamp) {

    if (!timestamp) {
        return "Unknown";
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


// Format activity-chart dates.
function formatActivityDate(dateValue) {

    if (!dateValue) {
        return "";
    }

    const date =
        new Date(`${dateValue}T00:00:00`);

    return date.toLocaleDateString(
        undefined,
        {
            month: "short",
            day: "numeric"
        }
    );
}


// Return the CSS class used by the risk badge.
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

// Escape CSV values so commas, quotes, and line breaks
// do not damage the CSV structure.
function escapeCsvValue(value) {

    const text =
        String(value ?? "");

    return (
        '"' +
        text.replaceAll(
            '"',
            '""'
        ) +
        '"'
    );
}

// Create and download a text-based file.
function downloadDashboardFile(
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


// =========================================================
// DASHBOARD - PDF CHART HELPERS
// =========================================================


// Create a temporary off-screen canvas for PDF chart export.
function createPdfCanvas(width = 900, height = 700) {

    const canvas =
        document.createElement("canvas");

    canvas.width = width;
    canvas.height = height;

    canvas.style.position = "fixed";
    canvas.style.left = "-10000px";
    canvas.style.top = "-10000px";

    document.body.appendChild(canvas);

    return canvas;
}


// Create a PDF-friendly Risk Distribution chart image.
// This does not modify the live Dashboard chart.
function createPdfRiskChartImage() {

    const canvas =
        createPdfCanvas();

    const chart =
        new Chart(
            canvas,
            {
                type: "doughnut",

                data: {
                    labels: [
                        "Low",
                        "Medium",
                        "High",
                        "Critical"
                    ],

                    datasets: [
                        {
                            data: [
                                dashboardData.low_count ?? 0,
                                dashboardData.medium_count ?? 0,
                                dashboardData.high_count ?? 0,
                                dashboardData.critical_count ?? 0
                            ],

                            backgroundColor: [
                                "#22c55e",
                                "#facc15",
                                "#f97316",
                                "#ef4444"
                            ],

                            borderColor: "#ffffff",
                            borderWidth: 3
                        }
                    ]
                },

                options: {
                    responsive: false,
                    animation: false,
                    cutout: "58%",

                    plugins: {
                        legend: {
                            position: "bottom",

                            labels: {
                                color: "#1f2937",
                                padding: 26,
                                usePointStyle: true,
                                pointStyle: "circle",
                                font: {
                                    size: 24
                                }
                            }
                        }
                    }
                }
            }
        );


    chart.update("none");

    const image =
        canvas.toDataURL(
            "image/png",
            1.0
        );

    chart.destroy();
    canvas.remove();

    return image;
}


// Create a PDF-friendly ML Classification chart image.
// This does not modify the live Dashboard chart.
function createPdfClassificationChartImage() {

    const canvas =
        createPdfCanvas();

    const chart =
        new Chart(
            canvas,
            {
                type: "doughnut",

                data: {
                    labels: [
                        "Legitimate",
                        "Phishing"
                    ],

                    datasets: [
                        {
                            data: [
                                dashboardData.legitimate_count ?? 0,
                                dashboardData.phishing_count ?? 0
                            ],

                            backgroundColor: [
                                "#38bdf8",
                                "#ef4444"
                            ],

                            borderColor: "#ffffff",
                            borderWidth: 3
                        }
                    ]
                },

                options: {
                    responsive: false,
                    animation: false,
                    cutout: "58%",

                    plugins: {
                        legend: {
                            position: "bottom",

                            labels: {
                                color: "#1f2937",
                                padding: 26,
                                usePointStyle: true,
                                pointStyle: "circle",
                                font: {
                                    size: 24
                                }
                            }
                        }
                    }
                }
            }
        );


    chart.update("none");

    const image =
        canvas.toDataURL(
            "image/png",
            1.0
        );

    chart.destroy();
    canvas.remove();

    return image;
}


// Create a PDF-friendly Analysis Activity chart image.
// This does not modify the live Dashboard chart.
function createPdfActivityChartImage() {

    const canvas =
        createPdfCanvas(
            1200,
            620
        );


    const activity =
        Array.isArray(
            dashboardData.activity_by_date
        )
            ? dashboardData.activity_by_date
            : [];


    const labels =
        activity.map(
            item =>
                formatActivityDate(item.date)
        );


    const counts =
        activity.map(
            item =>
                item.count ?? 0
        );


    const chart =
        new Chart(
            canvas,
            {
                type: "line",

                data: {
                    labels: labels,

                    datasets: [
                        {
                            label: "Analyses",
                            data: counts,

                            borderColor: "#0284c7",

                            backgroundColor:
                                "rgba(2, 132, 199, 0.12)",

                            pointBackgroundColor:
                                "#0284c7",

                            pointBorderColor:
                                "#0284c7",

                            pointRadius: 5,
                            pointHoverRadius: 5,

                            borderWidth: 3,
                            tension: 0.35,
                            fill: true
                        }
                    ]
                },

                options: {
                    responsive: false,
                    animation: false,

                    scales: {
                        x: {
                            grid: {
                                color:
                                    "rgba(100, 116, 139, 0.15)"
                            },

                            ticks: {
                                color: "#374151",
                                font: {
                                    size: 21
                                }
                            },

                            border: {
                                color:
                                    "rgba(100, 116, 139, 0.35)"
                            }
                        },

                        y: {
                            beginAtZero: true,

                            ticks: {
                                color: "#374151",
                                precision: 0,
                                font: {
                                    size: 21
                                }
                            },

                            grid: {
                                color:
                                    "rgba(100, 116, 139, 0.15)"
                            },

                            border: {
                                color:
                                    "rgba(100, 116, 139, 0.35)"
                            },

                            title: {
                                display: true,
                                text: "Number of Analyses",
                                color: "#374151",
                                font: {
                                    size: 21
                                }
                            }
                        }
                    },

                    plugins: {
                        legend: {
                            display: false
                        }
                    }
                }
            }
        );


    chart.update("none");

    const image =
        canvas.toDataURL(
            "image/png",
            1.0
        );

    chart.destroy();
    canvas.remove();

    return image;
}


// Export Dashboard statistics and activity as CSV.
function exportDashboardAsCsv() {

    if (!dashboardData) {

        dashboardMessage.textContent =
            "Dashboard data is not available to export.";

        return;
    }


    const lines = [];






    // =====================================================
    // SUMMARY
    // =====================================================

    lines.push(
        escapeCsvValue(
            "PHISHGUARD SECURITY DASHBOARD"
        )
    );

    lines.push(
        escapeCsvValue(
            `Generated: ${new Date().toLocaleString()}`
        )
    );

    lines.push("");

    lines.push(
        [
            "SUMMARY",
            "VALUE"
        ]
            .map(escapeCsvValue)
            .join(",")
    );

    lines.push(
        [
            "Total Analyses",
            dashboardData.total_analyses
        ]
            .map(escapeCsvValue)
            .join(",")
    );

    lines.push(
        [
            "Low Risk",
            dashboardData.low_count
        ]
            .map(escapeCsvValue)
            .join(",")
    );

    lines.push(
        [
            "Medium Risk",
            dashboardData.medium_count
        ]
            .map(escapeCsvValue)
            .join(",")
    );

    lines.push(
        [
            "High Risk",
            dashboardData.high_count
        ]
            .map(escapeCsvValue)
            .join(",")
    );

    lines.push(
        [
            "Critical Risk",
            dashboardData.critical_count
        ]
            .map(escapeCsvValue)
            .join(",")
    );


    // =====================================================
    // ML CLASSIFICATION
    // =====================================================

    lines.push("");

    lines.push(
        [
            "ML CLASSIFICATION",
            "COUNT"
        ]
            .map(escapeCsvValue)
            .join(",")
    );

    lines.push(
        [
            "Legitimate",
            dashboardData.legitimate_count
        ]
            .map(escapeCsvValue)
            .join(",")
    );

    lines.push(
        [
            "Phishing",
            dashboardData.phishing_count
        ]
            .map(escapeCsvValue)
            .join(",")
    );


    // =====================================================
    // ANALYSIS ACTIVITY
    // =====================================================

    lines.push("");

    lines.push(
        [
            "ACTIVITY DATE",
            "ANALYSES"
        ]
            .map(escapeCsvValue)
            .join(",")
    );


    const activity =
        Array.isArray(
            dashboardData.activity_by_date
        )
            ? dashboardData.activity_by_date
            : [];


    activity.forEach(
        item => {

            lines.push(
                [
                    item.date,
                    item.count
                ]
                    .map(escapeCsvValue)
                    .join(",")
            );
        }
    );


    // =====================================================
    // RECENT ANALYSES
    // =====================================================

    lines.push("");

    lines.push(
        [
            "ANALYSIS ID",
            "URL",
            "TIMESTAMP",
            "ML SCORE %",
            "ML CLASSIFICATION",
            "THREAT INTELLIGENCE",
            "RISK SCORE",
            "RISK LEVEL",
            "RECOMMENDED ACTION"
        ]
            .map(escapeCsvValue)
            .join(",")
    );


    const recent =
        Array.isArray(
            dashboardData.recent_analyses
        )
            ? dashboardData.recent_analyses
            : [];


    recent.forEach(
        (record, index) => {

            lines.push(
                [
                    index + 1,
                    record.url,
                    record.timestamp,
                    record.ml_score_percent,
                    record.ml_classification,
                    record.threat_intel_status,
                    record.risk_score,
                    record.risk_level,
                    record.recommended_action
                ]
                    .map(escapeCsvValue)
                    .join(",")
            );
        }
    );


    const csv =
        lines.join("\n");


    downloadDashboardFile(
        csv,
        "phishguard-dashboard.csv",
        "text/csv;charset=utf-8"
    );
}

// Export the Dashboard as a complete PDF security report.
function exportDashboardAsPdf() {

    if (!dashboardData) {

        dashboardMessage.textContent =
            "Dashboard data is not available to export.";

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


    // =====================================================
    // REPORT TITLE
    // =====================================================

    doc.setFontSize(20);

    doc.text(
        "PhishGuard Security Dashboard Report",
        14,
        16
    );


    doc.setFontSize(9);

    doc.text(
        `Generated: ${new Date().toLocaleString()}`,
        14,
        23
    );


    // =====================================================
    // SUMMARY STATISTICS
    // =====================================================

    doc.setFontSize(13);

    doc.text(
        "Summary",
        14,
        33
    );


    doc.autoTable({

        startY: 37,

        head: [
            [
                "Total Analyses",
                "Low",
                "Medium",
                "High",
                "Critical",
                "Legitimate",
                "Phishing"
            ]
        ],

        body: [
            [
                dashboardData.total_analyses,
                dashboardData.low_count,
                dashboardData.medium_count,
                dashboardData.high_count,
                dashboardData.critical_count,
                dashboardData.legitimate_count,
                dashboardData.phishing_count
            ]
        ],

        styles: {

            halign: "center",

            fontSize: 9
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
        }

    });


    // =====================================================
    // CHARTS
    // =====================================================

    let chartY =
        doc.lastAutoTable.finalY + 12;


    doc.setFontSize(13);

    doc.text(
        "Dashboard Visualisations",
        14,
        chartY
    );


    chartY += 5;


    // Create PDF-friendly chart images using temporary
    // off-screen charts with dark text for white backgrounds.
    const riskChartImage =
        createPdfRiskChartImage();


    const classificationChartImage =
        createPdfClassificationChartImage();


    const activityChartImage =
        createPdfActivityChartImage();


    // Risk distribution chart.
    doc.addImage(
        riskChartImage,
        "PNG",
        14,
        chartY,
        90,
        62
    );


    // ML classification chart.
    doc.addImage(
        classificationChartImage,
        "PNG",
        103,
        chartY,
        90,
        62
    );


    // Activity chart.
    doc.addImage(
        activityChartImage,
        "PNG",
        195,
        chartY,
        88,
        58
    );


    // Chart labels.
    doc.setFontSize(11);

    doc.text(
        "Risk Level Distribution",
        14,
        chartY + 69
    );

    doc.text(
        "ML Classification Results",
        105,
        chartY + 69
    );

    doc.text(
        "Analysis Activity",
        196,
        chartY + 69
    );


    // =====================================================
    // RECENT ANALYSES - NEW PAGE
    // =====================================================

    doc.addPage(
        "a4",
        "landscape"
    );


    doc.setFontSize(15);

    doc.text(
        "Recent Analyses",
        14,
        16
    );


    const recent =
        Array.isArray(
            dashboardData.recent_analyses
        )
            ? dashboardData.recent_analyses
            : [];


    const recentRows =
        recent.map(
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

                record.threat_intel_status,

                Number(
                    record.risk_score
                ).toFixed(2),

                record.risk_level
            ]
        );


    doc.autoTable({

        startY: 22,

        head: [
            [
                "#",
                "URL",
                "Date & Time",
                "ML Score",
                "ML Result",
                "TI Status",
                "Risk Score",
                "Risk Level"
            ]
        ],

        body: recentRows,

        styles: {

            fontSize: 8,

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
                cellWidth: 70
            },

            2: {
                cellWidth: 40
            },

            3: {
                cellWidth: 25
            },

            4: {
                cellWidth: 30
            },

            5: {
                cellWidth: 35
            },

            6: {
                cellWidth: 25
            },

            7: {
                cellWidth: 25
            }
        }

    });


    // =====================================================
    // SAVE REPORT
    // =====================================================

    doc.save(
        "phishguard-dashboard-report.pdf"
    );
}



// =========================================================
// DASHBOARD - STATISTIC CARDS
// =========================================================


// Display the values inside the five statistic cards.
function displayStatistics(data) {

    totalAnalyses.textContent =
        data.total_analyses ?? 0;

    lowCount.textContent =
        data.low_count ?? 0;

    mediumCount.textContent =
        data.medium_count ?? 0;

    highCount.textContent =
        data.high_count ?? 0;

    criticalCount.textContent =
        data.critical_count ?? 0;
}



// =========================================================
// DASHBOARD - RISK DISTRIBUTION CHART
// =========================================================


function createRiskDistributionChart(data) {

    // Remove the previous chart if one already exists.
    if (riskDistributionChart) {
        riskDistributionChart.destroy();
    }

    riskDistributionChart =
        new Chart(
            riskDistributionCanvas,
            {
                type: "doughnut",

                data: {

                    labels: [
                        "Low",
                        "Medium",
                        "High",
                        "Critical"
                    ],

                    datasets: [
                        {
                            data: [
                                data.low_count ?? 0,
                                data.medium_count ?? 0,
                                data.high_count ?? 0,
                                data.critical_count ?? 0
                            ],

                            backgroundColor: [
                                "#22c55e",
                                "#facc15",
                                "#f97316",
                                "#ef4444"
                            ],

                            borderColor: "#0c2233",

                            borderWidth: 3,

                            hoverOffset: 8
                        }
                    ]
                },

                options: {

                    responsive: true,

                    maintainAspectRatio: false,

                    cutout: "67%",

                    plugins: {

                        legend: {

                            position: "bottom",

                            labels: {

                                color: "#cbd5e1",

                                padding: 18,

                                usePointStyle: true,

                                pointStyle: "circle"
                            }
                        },

                        tooltip: {

                            callbacks: {

                                label: function(context) {

                                    const value =
                                        context.raw;

                                    const total =
                                        data.total_analyses || 0;

                                    const percentage =
                                        total > 0
                                            ? (
                                                (
                                                    value /
                                                    total
                                                ) * 100
                                            ).toFixed(1)
                                            : "0.0";

                                    return (
                                        `${context.label}: ` +
                                        `${value} ` +
                                        `(${percentage}%)`
                                    );
                                }
                            }
                        }
                    }
                }
            }
        );
}



// =========================================================
// DASHBOARD - ML CLASSIFICATION CHART
// =========================================================


function createClassificationChart(data) {

    if (classificationChart) {
        classificationChart.destroy();
    }

    classificationChart =
        new Chart(
            classificationCanvas,
            {
                type: "doughnut",

                data: {

                    labels: [
                        "Legitimate",
                        "Phishing"
                    ],

                    datasets: [
                        {
                            data: [
                                data.legitimate_count ?? 0,
                                data.phishing_count ?? 0
                            ],

                            backgroundColor: [
                                "#38bdf8",
                                "#ef4444"
                            ],

                            borderColor: "#0c2233",

                            borderWidth: 3,

                            hoverOffset: 8
                        }
                    ]
                },

                options: {

                    responsive: true,

                    maintainAspectRatio: false,

                    cutout: "67%",

                    plugins: {

                        legend: {

                            position: "bottom",

                            labels: {

                                color: "#cbd5e1",

                                padding: 18,

                                usePointStyle: true,

                                pointStyle: "circle"
                            }
                        },

                        tooltip: {

                            callbacks: {

                                label: function(context) {

                                    const value =
                                        context.raw;

                                    const total =
                                        (
                                            data.legitimate_count ?? 0
                                        ) +
                                        (
                                            data.phishing_count ?? 0
                                        );

                                    const percentage =
                                        total > 0
                                            ? (
                                                (
                                                    value /
                                                    total
                                                ) * 100
                                            ).toFixed(1)
                                            : "0.0";

                                    return (
                                        `${context.label}: ` +
                                        `${value} ` +
                                        `(${percentage}%)`
                                    );
                                }
                            }
                        }
                    }
                }
            }
        );
}



// =========================================================
// DASHBOARD - ANALYSIS ACTIVITY CHART
// =========================================================


function createActivityChart(activityData) {

    if (activityChart) {
        activityChart.destroy();
    }


    const activity =
        Array.isArray(activityData)
            ? activityData
            : [];


    const labels =
        activity.map(
            item =>
                formatActivityDate(item.date)
        );


    const counts =
        activity.map(
            item =>
                item.count ?? 0
        );


    activityChart =
        new Chart(
            activityCanvas,
            {
                type: "line",

                data: {

                    labels: labels,

                    datasets: [
                        {
                            label: "Analyses",

                            data: counts,

                            borderColor: "#38bdf8",

                            backgroundColor:
                                "rgba(56, 189, 248, 0.12)",

                            pointBackgroundColor:
                                "#38bdf8",

                            pointBorderColor:
                                "#38bdf8",

                            pointRadius: 4,

                            pointHoverRadius: 6,

                            borderWidth: 2,

                            tension: 0.35,

                            fill: true
                        }
                    ]
                },

                options: {

                    responsive: true,

                    maintainAspectRatio: false,

                    interaction: {

                        intersect: false,

                        mode: "index"
                    },

                    scales: {

                        x: {

                            grid: {

                                color:
                                    "rgba(148, 163, 184, 0.08)"
                            },

                            ticks: {

                                color: "#94a3b8"
                            },

                            border: {

                                color:
                                    "rgba(148, 163, 184, 0.2)"
                            }
                        },

                        y: {

                            beginAtZero: true,

                            ticks: {

                                color: "#94a3b8",

                                precision: 0
                            },

                            grid: {

                                color:
                                    "rgba(148, 163, 184, 0.10)"
                            },

                            border: {

                                color:
                                    "rgba(148, 163, 184, 0.2)"
                            },

                            title: {

                                display: true,

                                text: "Number of Analyses",

                                color: "#94a3b8"
                            }
                        }
                    },

                    plugins: {

                        legend: {

                            display: false
                        },

                        tooltip: {

                            callbacks: {

                                label: function(context) {

                                    return (
                                        "Analyses: " +
                                        context.raw
                                    );
                                }
                            }
                        }
                    }
                }
            }
        );
}



// =========================================================
// DASHBOARD - CREATE RECENT ANALYSIS TABLE ROW
// =========================================================


function createRecentAnalysisRow(record, index) {

    const riskClass =
        getRiskClass(record.risk_level);

    return `
        <tr>

            <td>
                ${index + 1}
            </td>

            <td class="dashboard-table-url">
                ${escapeHtml(record.url)}
            </td>

            <td>
                <span
                    class="dashboard-risk-badge ${riskClass}"
                >
                    ${escapeHtml(record.risk_level)}
                </span>
            </td>

            <td>
                ${Number(
                    record.risk_score
                ).toFixed(2)}
            </td>

            <td>
                ${escapeHtml(
                    record.ml_classification
                )}
            </td>

            <td>
                ${escapeHtml(
                    record.threat_intel_status
                )}
            </td>

            <td>
                ${formatTimestamp(
                    record.timestamp
                )}
            </td>

        </tr>
    `;
}



// =========================================================
// DASHBOARD - RENDER RECENT ANALYSES
// =========================================================


function renderRecentAnalyses(records) {

    recentList.innerHTML = "";


    if (
        !Array.isArray(records) ||
        records.length === 0
    ) {

        dashboardTableWrapper.hidden = true;

        dashboardEmpty.hidden = false;

        return;
    }


    dashboardTableWrapper.hidden = false;

    dashboardEmpty.hidden = true;


    recentList.innerHTML =
        records
            .map(createRecentAnalysisRow)
            .join("");
}



// =========================================================
// DASHBOARD - CREATE ALL CHARTS
// =========================================================


function createDashboardCharts(data) {

    createRiskDistributionChart(data);

    createClassificationChart(data);

    createActivityChart(
        data.activity_by_date
    );
}



// =========================================================
// DASHBOARD - LOAD DATA FROM FASTAPI
// =========================================================


async function loadDashboard() {

    dashboardLoading.hidden = false;

    dashboardContent.hidden = true;

    dashboardMessage.textContent = "";


    try {

        const response =
            await fetch(
                `${API_BASE_URL}/dashboard/stats`,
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


        if (!response.ok) {

            throw new Error(
                `HTTP ${response.status}`
            );
        }


        const data =
            await response.json();

        dashboardData = data;


        // Display statistic cards.
        displayStatistics(data);


        // Create all three Dashboard charts.
        createDashboardCharts(data);


        // Display the recent analysis records.
        renderRecentAnalyses(
            data.recent_analyses
        );


        // Show the complete Dashboard.
        dashboardContent.hidden = false;


    } catch (error) {

        console.error(
            "Dashboard loading error:",
            error
        );


        dashboardMessage.textContent =
            "Unable to load dashboard statistics. " +
            "Make sure the PhishGuard backend is running.";


    } finally {

        dashboardLoading.hidden = true;

    }
}

// =========================================================
// DASHBOARD - EXPORT EVENT LISTENERS
// =========================================================

// Open or close Dashboard export menu.
dashboardExportButton.addEventListener(
    "click",
    () => {

        dashboardExportMenu.hidden =
            !dashboardExportMenu.hidden;
    }
);

// Export Dashboard as PDF.
exportDashboardPdf.addEventListener(
    "click",
    () => {

        exportDashboardAsPdf();

        dashboardExportMenu.hidden = true;
    }
);


// Export Dashboard as CSV.
exportDashboardCsv.addEventListener(
    "click",
    () => {

        exportDashboardAsCsv();

        dashboardExportMenu.hidden = true;
    }
);

// Close export menu when clicking elsewhere.
document.addEventListener(
    "click",
    event => {

        const clickedInsideExport =
            event.target.closest(
                ".dashboard-export"
            );


        if (!clickedInsideExport) {

            dashboardExportMenu.hidden = true;
        }
    }
);




// =========================================================
// DASHBOARD - INITIAL LOAD
// =========================================================


// Load Dashboard data automatically when the page opens.
loadDashboard();
