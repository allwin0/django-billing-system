// ===========================================
// Billing System JavaScript
// ===========================================

document.addEventListener("DOMContentLoaded", function () {

    const productContainer = document.getElementById("product-container");
    const addButton = document.getElementById("addProduct");
    const billingForm = document.getElementById("billingForm");


    // ===========================================
    // Add New Product Row
    // ===========================================

    addButton.addEventListener("click", function () {

        const firstRow = document.querySelector(".product-row");

        const newRow = firstRow.cloneNode(true);

        newRow.querySelector(".product-select").value = "";

        newRow.querySelector(".quantity").value = 1;

        productContainer.appendChild(newRow);

    });


    // ===========================================
    // Remove Product Row
    // ===========================================

    productContainer.addEventListener("click", function (event) {

        if (event.target.classList.contains("remove-product")) {

            const rows = document.querySelectorAll(".product-row");

            if (rows.length === 1) {

                return;

            }

            event.target.closest(".product-row").remove();

        }

    });


    // ===========================================
    // Generate Bill
    // ===========================================

    billingForm.addEventListener("submit", function (event) {
        event.preventDefault();

        const customerEmail =
            document.getElementById("customer_email").value;

        const paidAmount =
            document.getElementById("paid_amount").value;


        // ---------------------------------------
        // Products
        // ---------------------------------------

        const products = [];

        document.querySelectorAll(".product-row").forEach(function (row) {

            const product = row.querySelector(".product-select").value;

            const quantity = row.querySelector(".quantity").value;

            if (product !== "") {

                products.push({

                    product_id: product,

                    quantity: parseInt(quantity)

                });

            }

        });


        // ---------------------------------------
        // Denominations
        // ---------------------------------------

        const denominations = {};

        document.querySelectorAll(".denomination").forEach(function (item) {

            denominations[item.name] = parseInt(item.value || 0);

        });


        // ---------------------------------------
        // Final Request
        // ---------------------------------------

        const requestData = {

            customer_email: customerEmail,

            paid_amount: Number(paidAmount),

            products: products,

            denominations: denominations

        };

        console.log(requestData);

        
        fetch("/api/generate-bill/", {

            method: "POST",

            headers: {

                "Content-Type": "application/json",

                "X-CSRFToken": getCookie("csrftoken")

            },

            body: JSON.stringify(requestData)

        })
        .then(response => response.json())
        .then(data => {

            console.log("API Response:", data);

            if (data.status) {
                window.location.href = "/invoice/" + data.bill_id + "/";
            }

});
    });

});


// ===========================================
// Get CSRF Token
// ===========================================

function getCookie(name) {

    let cookieValue = null;

    if (document.cookie && document.cookie !== "") {

        const cookies = document.cookie.split(";");

        for (let cookie of cookies) {

            cookie = cookie.trim();

            if (cookie.startsWith(name + "=")) {

                cookieValue = decodeURIComponent(
                    cookie.substring(name.length + 1)
                );

                break;

            }

        }

    }

    return cookieValue;

}