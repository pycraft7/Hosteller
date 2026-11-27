document.addEventListener("DOMContentLoaded", function () {
    const paymentForm = document.getElementById("paymentForm");
    const payButton = document.getElementById("payButton");
    const buttonText = document.getElementById("buttonText");
    const resultBox = document.getElementById("resultBox");
    const retryButton = document.getElementById("retryButton");
    const amountElem = document.getElementById("amount");
    const amountInput = document.getElementById("amountInput");
    const planSelect = document.getElementById("payPlan");

    if (!paymentForm || !payButton || !resultBox || !amountElem) {
        return;
    }

    function updateAmountFromPlan() {
        if (!planSelect || !amountInput) return;
        const opt = planSelect.options[planSelect.selectedIndex];
        const rawPrice = parseInt(opt.dataset.price || "10500", 10);
        const formatted = rawPrice.toLocaleString("en-IN");
        amountInput.value = String(rawPrice);
        amountElem.textContent = formatted;
        if (buttonText) {
            buttonText.textContent = "Pay Rs. " + formatted;
        }
    }

    if (planSelect) {
        planSelect.addEventListener("change", updateAmountFromPlan);
        updateAmountFromPlan();
    }

    paymentForm.addEventListener("submit", async function (e) {
        e.preventDefault();

        const selectedPayment = document.querySelector('input[name="payment_method"]:checked');
        if (!selectedPayment) {
            alert("Please select a payment method.");
            return;
        }

        const currentAmt = amountElem.textContent.trim();
        payButton.disabled = true;
        if (buttonText) buttonText.textContent = "Recording Payment...";

        try {
            const formData = new FormData(paymentForm);
            const response = await fetch(paymentForm.action, {
                method: "POST",
                headers: {
                    "X-Requested-With": "XMLHttpRequest"
                },
                body: formData
            });

            const data = await response.json();
            if (!response.ok || !data.ok) {
                alert(data.error || "Could not process payment. Please check your details.");
                payButton.disabled = false;
                if (buttonText) buttonText.textContent = "Pay Rs. " + currentAmt;
                return;
            }

            showPaymentSuccess(data);
        } catch (err) {
            alert("Network error while recording payment. Please try again.");
        } finally {
            payButton.disabled = false;
            if (buttonText) buttonText.textContent = "Pay Rs. " + amountElem.textContent.trim();
        }
    });

    function showPaymentSuccess(data) {
        resultBox.className = "result-box success";
        resultBox.style.display = "block";

        const icon = document.getElementById("resultIcon");
        if (icon) {
            icon.innerHTML = '<i class="fa-solid fa-circle-check" style="color:#16a34a;"></i>';
        }

        const title = document.getElementById("resultTitle");
        if (title) title.textContent = "Fee Payment Recorded";

        const msg = document.getElementById("resultMessage");
        if (msg) msg.textContent = "Your transaction has been verified and added to your Hosteller fee ledger.";

        const methodEl = document.getElementById("resultMethod");
        if (methodEl) methodEl.textContent = data.method || "DIGITAL WALLET";

        const cycleEl = document.getElementById("resultCycle");
        if (cycleEl) cycleEl.textContent = data.billing_month || "Current Month";

        const amtEl = document.getElementById("resultAmount");
        if (amtEl) amtEl.textContent = "Rs. " + data.amount;

        const transEl = document.getElementById("resultTransaction");
        if (transEl) transEl.textContent = data.transaction_id;

        const statusEl = document.getElementById("resultStatus");
        if (statusEl) statusEl.textContent = data.status || "COMPLETED";

        resultBox.scrollIntoView({ behavior: "smooth", block: "center" });
    }

    if (retryButton) {
        retryButton.addEventListener("click", function () {
            resultBox.style.display = "none";
            paymentForm.scrollIntoView({ behavior: "smooth", block: "start" });
        });
    }
});
