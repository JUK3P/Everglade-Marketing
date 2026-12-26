def load(p):
    return open(p, encoding='utf-8', newline='').read()
def save(p, s):
    open(p, 'w', encoding='utf-8', newline='').write(s)
def rep(s, old, new):
    c = s.count(old)
    assert c == 1, (old[:60], c)
    return s.replace(old, new)
p = 'script.js'
s = load(p)
s = rep(s, 'const paymentMethod = document.getElementById("payment-method");\r\n',
           'const paymentMethod = document.getElementById("payment-method");\r\nconst paymentSchedule = document.getElementById("payment-schedule");\r\n')
s = rep(s, '        paymentMethod: paymentMethod.value,\r\n',
           '        paymentMethod: paymentMethod.value,\r\n        paymentSchedule: paymentSchedule.value,\r\n')
s = rep(s, '    document.getElementById("preview-total").textContent =\r\n        formatMoney(grandTotal);\r\n}',
"""    document.getElementById("preview-total").textContent =
        formatMoney(grandTotal);

    const splitMode = paymentSchedule.value === "split";

    document.getElementById("preview-schedule").textContent =
        splitMode ? "50% deposit now, 50% at launch" : "Pay in full";

    const splitRow = document.getElementById("preview-split-row");
    if (splitRow) {
        splitRow.hidden = !splitMode;
        if (splitMode) {
            const half = grandTotal / 2;
            document.getElementById("preview-deposit").textContent = formatMoney(half);
            document.getElementById("preview-final").textContent = formatMoney(grandTotal - half);
        }
    }
}

paymentSchedule.addEventListener("change", updateInvoice);""".replace('\n', '\r\n'))
s = rep(s, '    paymentMethod.value = "Check";\r\n    invoiceNotes.value = "";',
           '    paymentMethod.value = "Check";\r\n    paymentSchedule.value = "full";\r\n    invoiceNotes.value = "";')
s = rep(s, '    paymentMethod.value = invoice.paymentMethod || "Check";\r\n',
           '    paymentMethod.value = invoice.paymentMethod || "Check";\r\n    paymentSchedule.value = invoice.paymentSchedule === "split" ? "split" : "full";\r\n')
s = rep(s, '                paymentMethod: "Check",\r\n',
           '                paymentMethod: "Check",\r\n                paymentSchedule: "full",\r\n')
s = rep(s, 'Payment: You pay by check, in full, once we agree on the project. I send an invoice by email with the exact amount.',
           'Payment: You pay by check in two parts: 50% when you accept the invoice, and 50% when the website is ready to launch. I send an invoice by email with the exact amount.')
save(p, s)
p = 'index.html'
s = load(p)
s = rep(s, '                    <select id="payment-method">\r\n                        <option value="Check">Check</option>\r\n                        <option value="Other - Contact for details">Other - Contact for details</option>\r\n                    </select>\r\n                </div>\r\n',
"""                    <select id="payment-method">
                        <option value="Check">Check</option>
                        <option value="Other - Contact for details">Other - Contact for details</option>
                    </select>
                </div>

                <div class="field">
                    <label>Payment Schedule</label>
                    <select id="payment-schedule">
                        <option value="full">Pay in full</option>
                        <option value="split">50% deposit, 50% at launch</option>
                    </select>
                </div>
""".replace('\n', '\r\n'))
s = rep(s, '                        <p>Payment Method: <strong id="preview-payment">Check</strong></p>\r\n',
"""                        <p>Payment Method: <strong id="preview-payment">Check</strong></p>
                        <p>Payment Schedule: <strong id="preview-schedule">Pay in full</strong></p>
                        <p id="preview-split-row" hidden>Deposit now (50%): <strong id="preview-deposit">$0.00</strong> &middot; Final payment at launch (50%): <strong id="preview-final">$0.00</strong></p>
""".replace('\n', '\r\n'))
s = rep(s, 'script.js?v=8', 'script.js?v=9')
save(p, s)
print('invoice-generator ok')
