def assignment_group(application):

    groups = {
        "Payment":"Payment Support",

        "Cards":"Cards Support",

        "Loan":"Loan Support",

        "UPI":"Digital Banking Support"
    }

    return groups.get(application,"L2 Production Support")
