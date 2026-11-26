const API_BASE_URL = "";


/* =========================
   GET PAGE ELEMENTS
========================= */

const urlInput =
    document.getElementById("url-input");

const analyzeButton =
    document.getElementById("analyze-button");

const resultsSection =
    document.getElementById("results-section");


const resultUrl =
    document.getElementById("result-url");

const riskSummary =
    document.getElementById("risk-summary");

const riskLevel =
    document.getElementById("risk-level");

const riskScore =
    document.getElementById("risk-score");

const riskAction =
    document.getElementById("risk-action");


const mlScore =
    document.getElementById("ml-score");

const mlClassification =
    document.getElementById("ml-classification");

const mlThreshold =
    document.getElementById("ml-threshold");


const ruleScore =
    document.getElementById("rule-score");

const ruleFindings =
    document.getElementById("rule-findings");


const tiStatus =
    document.getElementById("ti-status");

const tiScore =
    document.getElementById("ti-score");

const tiTarget =
    document.getElementById("ti-target");


const analysisMessage =
    document.getElementById("analysis-message");

const loadingIndicator =
    document.getElementById("loading-indicator");


/* =========================
   MESSAGE FUNCTIONS
========================= */

function showMessage(message, type = "info") {

    analysisMessage.textContent = message;

    analysisMessage.classList.remove(
        "error",
        "success",
        "info"
    );

    analysisMessage.classList.add(type);

}


function clearMessage() {

    analysisMessage.textContent = "";

    analysisMessage.classList.remove(
        "error",
        "success",
        "info"
    );

}


/* =========================
   LOADING STATE
========================= */

function setLoading(isLoading) {

    if (isLoading) {

        analyzeButton.disabled = true;

        analyzeButton.textContent =
            "Analyzing URL...";

        loadingIndicator.classList.remove(
            "loading-hidden"
        );

    }

    else {

        analyzeButton.disabled = false;

        analyzeButton.textContent =
            "Analyze URL";

        loadingIndicator.classList.add(
            "loading-hidden"
        );

    }

}


/* =========================
   ANALYZE URL
========================= */

async function analyzeURL() {

    const url =
        urlInput.value.trim();


    /* =========================
       VALIDATION
    ========================= */

    // Empty input
    if (!url) {

        showMessage(
            "Please enter a URL before starting the analysis.",
            "error"
        );

        urlInput.focus();

        return;
    }


    // Validate URL format and require HTTP/HTTPS
    let parsedURL;

    try {

        parsedURL = new URL(url);

    } catch (error) {

        showMessage(
            "Please enter a valid URL, including http:// or https://",
            "error"
        );

        urlInput.focus();

        return;
    }

    if (
        parsedURL.protocol !== "http:" &&
        parsedURL.protocol !== "https:"
    ) {

        showMessage(
            "Only HTTP and HTTPS URLs are supported.",
            "error"
        );

        urlInput.focus();

        return;
    }


    // Maximum URL length
    if (url.length > 2048) {

        showMessage(
            "The URL is too long. Maximum length is 2048 characters.",
            "error"
        );

        return;
    }


    /* =========================
       START ANALYSIS
    ========================= */

    clearMessage();


    // Hide previous results while a new URL
    // is being analyzed
    resultsSection.classList.add(
        "results-hidden"
    );


    setLoading(true);


    try {

        const response =
            await fetch(
                `${API_BASE_URL}/analyze/url`,
                {
                    method: "POST",

                    headers: {
                        "Content-Type": "application/json",
                        ...getAuthHeaders()
                    },

                    body: JSON.stringify({
                        url: url
                    })
                }
            );


        /* =========================
           API ERROR
        ========================= */

        if (!response.ok) {

            let errorMessage =
                "The URL could not be analyzed.";


            try {

                const errorData =
                    await response.json();


                console.error(
                    "API error:",
                    errorData
                );


                // FastAPI validation error
                if (
                    response.status === 422
                ) {

                    errorMessage =
                        "The URL format is invalid. Please check the URL and try again.";

                }


                // Backend/server error
                else if (
                    response.status >= 500
                ) {

                    errorMessage =
                        "The analysis server encountered an error. Please try again.";

                }

            }

            catch (error) {

                console.error(
                    "Could not read API error response:",
                    error
                );

            }


            showMessage(
                errorMessage,
                "error"
            );


            return;

        }


        /* =========================
           SUCCESSFUL RESPONSE
        ========================= */

        const data =
            await response.json();


        console.log(
            "Analysis result:",
            data
        );


        displayResults(data);

    }


    /* =========================
       CONNECTION ERROR
    ========================= */

    catch (error) {

        console.error(
            "Connection error:",
            error
        );


        showMessage(
            "Could not connect to the analysis server. Please make sure the backend is running.",
            "error"
        );

    }


    /* =========================
       END LOADING
    ========================= */

    finally {

        setLoading(false);

    }

}


/* =========================
   DISPLAY RESULTS
========================= */

function displayResults(data) {

    /* -------------------------
       URL
    ------------------------- */

    resultUrl.textContent =
        data.url;


    /* -------------------------
       FINAL RISK
    ------------------------- */

    riskLevel.textContent =
        data.risk_level.toUpperCase();


    riskScore.textContent =
        Number(
            data.risk_score
        ).toFixed(2);


    riskAction.textContent =
        data.recommended_action;


    /* -------------------------
       MACHINE LEARNING
    ------------------------- */

    mlScore.textContent =
        `${Number(
            data.ml_score_percent
        ).toFixed(2)}%`;


    mlClassification.textContent =
        data.ml_classification;


    mlThreshold.textContent =
        `${Number(
            data.ml_threshold * 100
        ).toFixed(0)}%`;


    // Reset ML badge classes
    mlClassification.classList.remove(
        "status-danger",
        "status-safe"
    );


    // Apply classification color
    if (
        data.ml_classification
            .toLowerCase() === "phishing"
    ) {

        mlClassification.classList.add(
            "status-danger"
        );

    }

    else {

        mlClassification.classList.add(
            "status-safe"
        );

    }


    /* -------------------------
       RULE-BASED ANALYSIS
    ------------------------- */

    ruleScore.textContent =
        `${data.rule_score} / 100`;


    ruleFindings.innerHTML = "";


    if (
        data.rule_findings &&
        data.rule_findings.length > 0
    ) {

        data.rule_findings.forEach(
            function (finding) {

                const item =
                    document.createElement("li");


                item.textContent =
                    finding;


                ruleFindings.appendChild(
                    item
                );

            }
        );

    }

    else {

        const item =
            document.createElement("li");


        item.textContent =
            "No suspicious rule-based indicators detected.";


        ruleFindings.appendChild(
            item
        );

    }


    /* -------------------------
       THREAT INTELLIGENCE
    ------------------------- */

    tiStatus.textContent =
        data.threat_intel_status;


    tiScore.textContent =
        `${data.ti_score} / 100`;


    tiTarget.textContent =
        data.phishtank_target || "—";


    // Reset TI badge classes
    tiStatus.classList.remove(
        "status-danger",
        "status-safe",
        "status-warning",
        "status-neutral"
    );


    // Verified phishing
    if (
        data.threat_intel_status ===
        "Verified Phishing"
    ) {

        tiStatus.classList.add(
            "status-danger"
        );

    }


    // Feed unavailable
    else if (
        data.threat_intel_status ===
        "Unavailable"
    ) {

        tiStatus.classList.add(
            "status-warning"
        );

    }


    // Not Found
    else {

        tiStatus.classList.add(
            "status-neutral"
        );

    }


    /* -------------------------
       RISK COLOR
    ------------------------- */

    riskSummary.classList.remove(
        "risk-low",
        "risk-medium",
        "risk-high",
        "risk-critical"
    );


    const level =
        data.risk_level.toLowerCase();


    riskSummary.classList.add(
        `risk-${level}`
    );


    /* -------------------------
       SHOW RESULTS
    ------------------------- */

    resultsSection.classList.remove(
        "results-hidden"
    );


    // Success message
    showMessage(
        "Analysis completed successfully.",
        "success"
    );


    // Move user to results
    resultsSection.scrollIntoView({
        behavior: "smooth",
        block: "start"
    });

}


/* =========================
   BUTTON CLICK
========================= */

analyzeButton.addEventListener(
    "click",
    analyzeURL
);


/* =========================
   ENTER KEY
========================= */

urlInput.addEventListener(
    "keydown",
    function (event) {

        if (event.key === "Enter") {

            analyzeURL();

        }

    }
);


/* =========================
   CLEAR MESSAGE WHEN TYPING
========================= */

urlInput.addEventListener(
    "input",
    function () {

        clearMessage();

    }
);
