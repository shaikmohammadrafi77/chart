// Example: Bug Status Chart using Chart.js
document.addEventListener("DOMContentLoaded", function() {
    const ctx = document.getElementById('bugStatusChart');
    if (ctx) {
        new Chart(ctx, {
            type: 'doughnut',
            data: {
                labels: ['Critical', 'Major', 'Minor', 'Trivial'],
                datasets: [{
                    label: 'Bug Severity Distribution',
                    data: window.bugData || [5, 10, 7, 3], // replace with server data
                    backgroundColor: [
                        'rgba(255, 0, 0, 0.6)',
                        'rgba(255, 165, 0, 0.6)',
                        'rgba(0, 128, 0, 0.6)',
                        'rgba(128, 128, 128, 0.6)'
                    ],
                    borderWidth: 1
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: { position: 'bottom' }
                }
            }
        });
    }

    // Bug filter by severity
    const filterSelect = document.getElementById('filterSeverity');
    if (filterSelect) {
        filterSelect.addEventListener('change', function() {
            const severity = this.value;
            const rows = document.querySelectorAll('.bug-row');
            rows.forEach(row => {
                if (severity === 'All' || row.dataset.severity === severity) {
                    row.style.display = '';
                } else {
                    row.style.display = 'none';
                }
            });
        });
    }
});
