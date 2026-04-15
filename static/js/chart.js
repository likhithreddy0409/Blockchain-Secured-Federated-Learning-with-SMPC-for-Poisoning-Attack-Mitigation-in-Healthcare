let rounds = [];
let clean = [];
let poisoned = [];

const ctx = document.getElementById("accChart");

const chart = new Chart(ctx, {
    type: "line",
    data: {
        labels: rounds,
        datasets: [
            {
                label: "Clean Accuracy",
                data: clean,
                borderColor: "green",
                borderWidth: 3,
                fill: false
            },
            {
                label: "Poisoned Accuracy",
                data: poisoned,
                borderColor: "red",
                borderWidth: 3,
                fill: false
            }
            
        ]
    }
});
fetch("/model_weights")
.then(res => res.json())
.then(data => {
    const ctx = document.getElementById("weightsChart").getContext("2d");

    new Chart(ctx, {
        type: "line",
        data: {
            labels: data.rounds,
            datasets: [{
                label: "Global Weight Norm",
                data: data.weights,
                tension: 0.4,
                borderWidth: 3,
                pointRadius: 4
            }]
        },
        options: {
            responsive: true,
            plugins: {
                legend: { display: true }
            },
            scales: {
                x: { title: { display: true, text: "Federated Rounds" }},
                y: { title: { display: true, text: "Weight Norm" }}
            }
        }
    });
});

function runFL(){
    fetch("/train")
    .then(res => res.json())
    .then(data => {

        rounds.push(data.round);
        clean.push(data.clean_acc[data.clean_acc.length - 1]);
        poisoned.push(data.poisoned_acc[data.poisoned_acc.length - 1]);
        chart.update();

        let ul = document.getElementById("clients");
        ul.innerHTML = "";
        data.norms.forEach((n,i)=>{
            ul.innerHTML += `<li>Client ${i+1} | Norm: ${n} | Reputation: ${data.reputation[i]}</li>`;
        });

        document.getElementById("blocks").innerText = data.blocks;
        document.getElementById("hash").innerText = data.hash;
    });
}
