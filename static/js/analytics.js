let severityChart = null;

let statusChart = null;

let trendChart = null;

let analyticsRequestId = 0;


function renderSeverityChart(distribution) {

    if (severityChart) {

        severityChart.destroy();
    }

    const labels = distribution.map(
        item => item.label
    );

    const values = distribution.map(
        item => item.count
    );

    severityChart = new Chart(

        document.getElementById("severityChart"),

        {

            type: "doughnut",

            data: {

                labels: labels,

                datasets: [{

                    data: values,

                    backgroundColor: [
                        "#4ade80",
                        "#fbbf24",
                        "#fb923c",
                        "#f87171"
                    ],

                    borderWidth: 0,

                    hoverOffset: 8

                }]
            },

            options: {

                responsive: true,

                maintainAspectRatio: false,

                cutout: "68%",

                plugins: {

                    legend: {

                        position: "bottom",

                        labels: {

                            color: "#cbd5e1",

                            padding: 18

                        }
                    }
                }
            }
        }
    );
}


function renderStatusChart(distribution) {

    if (statusChart) {

        statusChart.destroy();
    }

    statusChart = new Chart(

        document.getElementById("statusChart"),

        {

            type: "bar",

            data: {

                labels: distribution.map(
                    item => item.label
                ),

                datasets: [{

                    label: "Incidents",

                    data: distribution.map(
                        item => item.count
                    ),

                    backgroundColor: [
                        "#60a5fa",
                        "#fbbf24",
                        "#4ade80",
                        "#94a3b8"
                    ],

                    borderRadius: 6,

                    maxBarThickness: 55

                }]
            },

            options: {

                responsive: true,

                maintainAspectRatio: false,

                plugins: {

                    legend: {
                        display: false
                    }
                },

                scales: {

                    x: {

                        ticks: {
                            color: "#94a3b8"
                        },

                        grid: {
                            display: false
                        }
                    },

                    y: {

                        beginAtZero: true,

                        ticks: {

                            color: "#94a3b8",

                            precision: 0

                        },

                        grid: {
                            color: "#334155"
                        }
                    }
                }
            }
        }
    );
}


function renderTrendChart(trend) {

    if (trendChart) {

        trendChart.destroy();
    }

    trendChart = new Chart(

        document.getElementById("trendChart"),

        {

            type: "line",

            data: {

                labels: trend.map(
                    item => item.date
                ),

                datasets: [{

                    label: "Reported Incidents",

                    data: trend.map(
                        item => item.count
                    ),

                    borderColor: "#60a5fa",

                    backgroundColor:
                        "rgba(59, 130, 246, 0.15)",

                    borderWidth: 2,

                    fill: true,

                    tension: 0.3,

                    pointRadius: 3,

                    pointHoverRadius: 6

                }]
            },

            options: {

                responsive: true,

                maintainAspectRatio: false,

                plugins: {

                    legend: {

                        labels: {
                            color: "#cbd5e1"
                        }
                    }
                },

                scales: {

                    x: {

                        ticks: {

                            color: "#94a3b8",

                            maxTicksLimit: 10

                        },

                        grid: {
                            display: false
                        }
                    },

                    y: {

                        beginAtZero: true,

                        ticks: {

                            color: "#94a3b8",

                            precision: 0

                        },

                        grid: {
                            color: "#334155"
                        }
                    }
                }
            }
        }
    );
}


async function loadAnalytics() {

    const requestId = ++analyticsRequestId;

    const days = document
        .getElementById("analyticsDays")
        .value;

    try {

        if (typeof Chart === "undefined") {

            throw new Error(
                "Chart.js failed to load."
            );
        }

        const data = await apiRequest(

            `/analytics/overview?days=${days}`

        );

        if (requestId !== analyticsRequestId) {

            return;
        }

        document.getElementById("resolutionRate")
            .textContent = `${data.resolution_rate}%`;

        document.getElementById("resolutionProgress")
            .style.width = `${data.resolution_rate}%`;

        document.getElementById("inProgressCount")
            .textContent = data.in_progress_incidents;

        document.getElementById("closedCount")
            .textContent = data.closed_incidents;


        renderSeverityChart(
            data.severity_distribution
        );

        renderStatusChart(
            data.status_distribution
        );

        renderTrendChart(
            data.daily_trend
        );

        showMessage("dashboardMessage", "");

    } catch (error) {

        if (requestId === analyticsRequestId) {

            showMessage(

                "dashboardMessage",

                "Unable to load analytics: " +
                error.message

            );
        }
    }
}


document.getElementById("analyticsDays")
    .addEventListener("change", loadAnalytics);
