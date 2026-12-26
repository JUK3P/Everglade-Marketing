p = 'index.html'
s = open(p, encoding='utf-8', newline='').read()
def rep(s, old, new):
    c = s.count(old)
    assert c == 1, (old[:60], c)
    return s.replace(old, new)
s = rep(s, '"text": "You pay by check, in full, once we agree on the project. I send an invoice by email that shows the exact amount. If you are not happy with your website, you can use a revision round or ask for a full refund."',
           '"text": "You pay by check in two parts: 50% when you accept the invoice, and 50% when the website is ready to launch. I send an invoice by email that shows the exact amount. If you are not happy with your website, you can use a revision round or ask for a full refund."')
s = rep(s, """                    <p>
                        You pay by check, in full, once we successfully agree
                        on the project. I send you an invoice by email, and it
                        shows the exact amount. If you are not happy with your
                        website, you can use a revision round or ask for a full
                        refund.
                    </p>""", """                    <p>
                        You pay by check in two parts: 50% when you accept the
                        invoice, and 50% when the website is ready to launch.
                        I send you an invoice by email, and it shows the exact
                        amount. If you are not happy with your website, you can
                        use a revision round or ask for a full refund.
                    </p>""")
s = rep(s, """                <p>
                    Website development starts when you accept the invoice,
                    not when the check has arrived. The website files are not
                    transferred to you until the check has arrived and I have
                    verified it.
                </p>""", """                <p>
                    You pay 50% when you accept the invoice, and 50% when the
                    website is ready to launch. Website development starts when
                    the first payment has arrived. The website files are not
                    transferred to you until the second payment has arrived and
                    I have verified it.
                </p>""")
open(p, 'w', encoding='utf-8', newline='').write(s)
print('site ok')
