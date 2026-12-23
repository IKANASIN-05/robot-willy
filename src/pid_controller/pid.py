class PIDController:
    def __init__(
        self,
        kp,
        ki,
        kd,
        setpoint=0.0,
        integral_limit=None,
    ):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.setpoint = setpoint
        self.integral_limit = integral_limit

        if integral_limit is not None and integral_limit <= 0:
            raise ValueError("integral_limit harus lebih besar dari 0")

        self.integral = 0.0
        self.previous_error = 0.0

    def compute(self, measurement, dt):
        if dt <= 0:
            raise ValueError("dt harus lebih besar dari 0")

        error = self.setpoint - measurement

        self.integral += error * dt

        # Anti-Windup: batasi akumulasi nilai integral.
        if self.integral_limit is not None:
            self.integral = max(
                -self.integral_limit,
                min(self.integral_limit, self.integral),
            )

        derivative = (error - self.previous_error) / dt

        output = (
            self.kp * error
            + self.ki * self.integral
            + self.kd * derivative
        )

        self.previous_error = error

        return output
