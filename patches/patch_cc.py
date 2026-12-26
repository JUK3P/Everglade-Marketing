def load(p):
    return open(p, encoding='utf-8', newline='').read()
def save(p, s):
    open(p, 'w', encoding='utf-8', newline='').write(s)
def rep(s, old, new):
    c = s.count(old)
    assert c == 1, (old[:60], c)
    return s.replace(old, new)
p = 'client-hub.js'
s = load(p)
s = rep(s, """    var NOTE_TYPES = [
        { id: 'note', label: 'Note' },
        { id: 'call', label: 'Call' },
        { id: 'meeting', label: 'Meeting' },
        { id: 'email', label: 'Email' },
        { id: 'followup', label: 'Follow-up' }
    ];""", """    var NOTE_TYPES = [
        { id: 'note', label: 'Note' },
        { id: 'call', label: 'Call' },
        { id: 'meeting', label: 'Meeting' },
        { id: 'email', label: 'Email' },
        { id: 'followup', label: 'Follow-up' }
    ];
    var PACKAGE_OPTIONS = [
        { id: '', label: 'Custom (no package)' },
        { id: 'Starter', label: 'Starter ($599)' },
        { id: 'Professional', label: 'Professional ($999)' },
        { id: 'Premium', label: 'Premium ($1,799)' }
    ];
    var PACKAGE_PRICES = { Starter: 599, Professional: 999, Premium: 1799 };""")
s = rep(s, """            html += selectField('clientId', 'Client', clientOptionList(), v.clientId || '');
            html += textField('amount', 'Amount (USD)', v.amount ? v.amount : '', { type: 'number', min: 0, step: '0.01', ph: '599' });""",
"""            html += selectField('clientId', 'Client', clientOptionList(), v.clientId || '');
            html += selectField('package', 'Package', PACKAGE_OPTIONS, v.package || '');
            html += textField('amount', 'Amount (USD)', v.amount ? v.amount : '', { type: 'number', min: 0, step: '0.01', ph: '599' });""")
s = rep(s, """            html += selectField('clientId', 'Client', clientOptionList(), v.clientId || '');
            html += textField('amount', 'Amount (USD)', v.amount ? v.amount : '', { type: 'number', min: 0, step: '0.01', ph: '999' });""",
"""            html += selectField('clientId', 'Client', clientOptionList(), v.clientId || '');
            html += selectField('package', 'Package', PACKAGE_OPTIONS, v.package || '');
            html += textField('amount', 'Amount (USD)', v.amount ? v.amount : '', { type: 'number', min: 0, step: '0.01', ph: '999' });""")
s = rep(s, """        $('record-fields').innerHTML = buildForm(type, values);
        var errEl = $('record-error');""", """        $('record-fields').innerHTML = buildForm(type, values);

        var pkgField = $('rf-package');
        var amountField = $('rf-amount');
        if (pkgField && amountField) {
            if (values.package && PACKAGE_PRICES[values.package] && !values.amount) {
                amountField.value = PACKAGE_PRICES[values.package];
            }
            pkgField.addEventListener('change', function () {
                var price = PACKAGE_PRICES[pkgField.value];
                if (price) amountField.value = price;
            });
        }

        var errEl = $('record-error');""")
s = rep(s, """            rec.title = raw.title.slice(0, 90);
            rec.clientId = clientKnown(clients, raw.clientId) ? raw.clientId : '';
            rec.amount = value;""", """            rec.title = raw.title.slice(0, 90);
            rec.clientId = clientKnown(clients, raw.clientId) ? raw.clientId : '';
            rec.package = PACKAGE_PRICES[raw.package] ? raw.package : '';
            rec.amount = value;""")
s = rep(s, """            rec.number = raw.number.slice(0, 30);
            rec.clientId = clientKnown(clients, raw.clientId) ? raw.clientId : '';
            rec.amount = value;""", """            rec.number = raw.number.slice(0, 30);
            rec.clientId = clientKnown(clients, raw.clientId) ? raw.clientId : '';
            rec.package = PACKAGE_PRICES[raw.package] ? raw.package : '';
            rec.amount = value;""")
s = rep(s, "'Payment: You pay by check, in full, once we agree on the project. You own the design and code after the final payment, and I hand over all files when the site goes live.'",
           "'Payment: You pay by check in two parts: 50% when you accept this invoice, and 50% when the website is ready to launch. You own the design and code after the final payment, and I hand over all files when the site goes live.'")
s = rep(s, "var EMAIL_PAYMENT = 'Payment: You pay by check, in full, once we agree on the project. I send an invoice by email with the exact amount. If you are not happy with the website, you can use a revision round or ask for a full refund. You own the design and code after the final payment, and I hand over all files when the site goes live.';",
           "var EMAIL_PAYMENT = 'Payment: You pay by check in two parts: 50% when you accept the invoice, and 50% when the website is ready to launch. I send an invoice by email with the exact amount. If you are not happy with the website, you can use a revision round or ask for a full refund. You own the design and code after the final payment, and I hand over all files when the site goes live.';")
s = rep(s, """        if (isDateStr(deal.closeDate)) lines.push('Planned start: ' + formatDate(deal.closeDate));
        lines.push('');
        lines.push(EMAIL_PAYMENT);""", """        if (isDateStr(deal.closeDate)) lines.push('Planned start: ' + formatDate(deal.closeDate));
        lines.push('');
        lines.push(EMAIL_PAYMENT);
        lines.push('');
        lines.push('Limited offer: The Instagram code EVERGLADE100 gives $100 off your total, on packages and add-ons. Limited to the next 2 booked projects. Enter it in the inquiry form on my site.');""")
save(p, s)
p = 'client-hub.html'
s = rep(load(p), 'client-hub.js?v=25', 'client-hub.js?v=26')
save(p, s)
print('control-center ok')
