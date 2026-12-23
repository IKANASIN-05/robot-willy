from pid_controller.pid import PIDController


def main():
    pid = PIDController(
        kp=2.0,
        ki=0.5,
        kd=0.1,
        setpoint=10.0,
    )

    measurement = 0.0
    dt = 0.1

    for step in range(10):
        output = pid.compute(measurement, dt)
        measurement += output * dt

        print(
            f"Step {step + 1}: "
            f"Measurement={measurement:.2f}, "
            f"Output={output:.2f}"
        )


if __name__ == "__main__":
    main()
