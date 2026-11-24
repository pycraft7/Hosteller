
const payButton = document.getElementById("payButton");
const resultBox = document.getElementById("resultBox");
const retryButton = document.getElementById("retryButton");

const amount = document.getElementById("amount").textContent;

payButton.addEventListener("click", function () {

    const selectedPayment = document.querySelector(
        'input[name="payment"]:checked'
    );

    if (!selectedPayment) {
        alert("Please select a payment method!");
        return;
    }

    const method = selectedPayment.value;

    payButton.disabled = true;
    payButton.textContent = "Processing Payment...";

    resultBox.style.display = "none";
    resultBox.className = "result-box";

    setTimeout(function () {

        // Demo mode: simulate a successful payment.
        showPaymentSuccess(method);

        payButton.disabled = false;
        payButton.textContent = "Pay Rs. " + amount;

    }, 2000);

});


function showPaymentSuccess(method) {

    const transactionId =
        "HR-DEMO-" + Date.now();

    resultBox.className = "result-box success";

    document.getElementById("resultIcon").textContent = "✓";

    document.getElementById("resultTitle").textContent =
        "Payment Successful!";

    document.getElementById("resultMessage").textContent =
        "Your Hostel Room payment demo was successful.";

    document.getElementById("resultMethod").textContent =
        method.toUpperCase();

    document.getElementById("resultAmount").textContent =
        "NPR " + amount;

    document.getElementById("resultTransaction").textContent =
        transactionId;

    document.getElementById("resultStatus").textContent =
        "DEMO SUCCESS";

    resultBox.scrollIntoView({
        behavior: "smooth",
        block: "center"
    });

}


// Optional demo failure screen.
function showPaymentFailure() {

    resultBox.className = "result-box failed";

    document.getElementById("resultIcon").textContent = "✕";

    document.getElementById("resultTitle").textContent =
        "Payment Failed!";

    document.getElementById("resultMessage").textContent =
        "Your demo payment was not completed.";

    document.getElementById("resultMethod").textContent = "-";

    document.getElementById("resultAmount").textContent =
        "NPR " + amount;

    document.getElementById("resultTransaction").textContent = "-";

    document.getElementById("resultStatus").textContent =
        "FAILED";

    resultBox.scrollIntoView({
        behavior: "smooth"
    });

}


retryButton.addEventListener("click", function () {

    resultBox.style.display = "none";

    document.querySelectorAll(
        'input[name="payment"]'
    ).forEach(input => input.checked = false);

    payButton.textContent = "Pay Rs. " + amount;

});
