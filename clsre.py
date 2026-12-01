def make_alert_checker(limit):
    def check(temperature):
        return temperature >= limit

    return check


check_machine_a = make_alert_checker(80)
check_machine_b = make_alert_checker(90)

print("Machine A alert:", check_machine_a(85))
print("Machine B alert:", check_machine_b(85))