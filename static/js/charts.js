document.addEventListener('DOMContentLoaded', function() {
    var ctx = document.getElementById('bugStatusChart').getContext('2d');
    var bugStatusChart = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: ['Open', 'In Progress', 'Fixed', 'Closed'],
            datasets: [{
                label: '# of Bugs',
                data: [12, 19, 3, 5], // Example, replace with backend data
                backgroundColor: ['#f44336','#ff9800','#4caf50','#2196f3']
            }]
        }
    });
});
