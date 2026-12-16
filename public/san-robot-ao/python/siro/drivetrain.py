# Bộ điều khiển "đi thẳng X cm" và "quay X độ" cho robot chuẩn Sân Robot Ảo (G2).
#
# Vì sao cần: lệnh motor trần (on_for_degrees) chỉ đếm góc quay của bánh. Khi bánh
# tăng tốc hay phanh gấp, bánh trượt trên sân nên robot đi thiếu/thừa vài cm và
# quay lệch vài độ. Bộ điều khiển này:
#   - tăng tốc và giảm tốc dần (bánh ít trượt hơn),
#   - giữ hướng bằng gyro khi đi thẳng,
#   - quay theo gyro, chậm dần khi gần tới góc đích.
#
# Dùng:
#   from siro.drivetrain import Drivetrain
#   robot = Drivetrain()            # bánh trái cổng A, phải cổng B, gyro cổng 3
#   robot = Drivetrain(wheel_diameter=9.5493)   # robot bánh to
#   robot.drive_for(50)             # đi tới 50 cm (số âm: đi lùi)
#   robot.turn_for(90)              # quay phải 90 độ (số âm: quay trái)
#
# Xe 4 bánh (omni, mecanum) của bảng Lắp ráp xe: bánh sau trái A, sau phải B,
# trước trái C, trước phải D.
#   robot = Drivetrain(front_left_port=OUTPUT_C, front_right_port=OUTPUT_D, mecanum=True)
#   robot.drive_for(30)             # 4 bánh cùng quay
#   robot.strafe_for(20)            # mecanum: đi ngang sang phải 20 cm (số âm: sang trái)
#   robot.move_for(45, 20)          # mecanum: đi 20 cm theo hướng 45° (0 tới, 90 phải, -90 trái, 180 lùi)
#   tank = MoveTank4()              # như MoveTank nhưng bánh trước quay theo bánh sau cùng bên
#   tank.on4(50, -50, -50, 50)      # đặt riêng từng bánh A, B, C, D (%): mecanum đi ngang sang trái
#
# Động học mecanum kiểu X (con lăn nhìn từ trên tạo hình chữ X), vx tới, vy sang phải, w quay phải:
#   A = vx - vy + w,  B = vx + vy - w,  C = vx + vy + w,  D = vx - vy - w

import math
import time
from ev3dev2.motor import MoveTank, SpeedValue, SpeedPercent, SpeedNativeUnits, OUTPUT_A, OUTPUT_B, OUTPUT_C, OUTPUT_D
from ev3dev2.sensor.lego import GyroSensor

LOOP_DELAY = 0.005


def _clamp(x, lo, hi):
    if x < lo:
        return lo
    if x > hi:
        return hi
    return x


# Thông số robot chuẩn (co-ban.json). Biến thể khác truyền vào khi tạo Drivetrain;
# khối lệnh tiếng Việt (G4) sẽ tự điền từ cấu hình robot đang chọn.
WHEEL_DIAMETER_CM = 6.3662   # chu vi 20 cm
WHEEL_SPACING_CM = 16.0      # tâm bánh trái đến tâm bánh phải


class MoveTank4(MoveTank):
    """MoveTank cho xe 4 bánh: bánh trước quay cùng lệnh với bánh sau cùng bên.

    left_motor, right_motor là bánh sau (A, B) như xe 2 bánh; bánh trước nằm trong self.front.
    """

    def __init__(self, left_port=OUTPUT_A, right_port=OUTPUT_B,
                 front_left_port=OUTPUT_C, front_right_port=OUTPUT_D):
        MoveTank.__init__(self, left_port, right_port)
        self.front = MoveTank(front_left_port, front_right_port)
        self.front_left_motor = self.front.left_motor
        self.front_right_motor = self.front.right_motor

    def on(self, left_speed, right_speed):
        self.front.on(left_speed, right_speed)
        MoveTank.on(self, left_speed, right_speed)

    def on4(self, a, b, c, d):
        """Đặt riêng tốc độ (%) bánh sau trái A, sau phải B, trước trái C, trước phải D."""
        MoveTank.on(self, _clamp(a, -100, 100), _clamp(b, -100, 100))
        self.front.on(_clamp(c, -100, 100), _clamp(d, -100, 100))

    def off(self, motors=None, brake=True):
        if motors is None:
            self.front.off(None, brake)
        MoveTank.off(self, motors, brake)

    def on_for_degrees(self, left_speed, right_speed, degrees, brake=True, block=True):
        self.front.on_for_degrees(left_speed, right_speed, degrees, brake, False)
        MoveTank.on_for_degrees(self, left_speed, right_speed, degrees, brake, False)
        if block:
            self._block()
            self.front._block()

    def on_for_rotations(self, left_speed, right_speed, rotations, brake=True, block=True):
        self.on_for_degrees(left_speed, right_speed, rotations * 360, brake, block)

    def on_for_seconds(self, left_speed, right_speed, seconds, brake=True, block=True):
        self.front.on_for_seconds(left_speed, right_speed, seconds, brake, False)
        MoveTank.on_for_seconds(self, left_speed, right_speed, seconds, brake, False)
        if block:
            self._block()
            self.front._block()

    def positions(self):
        """Góc (độ) của bánh A, B, C, D."""
        return (self.left_motor.position, self.right_motor.position,
                self.front_left_motor.position, self.front_right_motor.position)


class MoveSteering4(MoveTank4):
    """MoveSteering cho xe 4 bánh (bánh trước theo bánh sau cùng bên)."""

    def get_speed_steering(self, steering, speed):
        # Như MoveSteering.get_speed_steering (Skulpt không cho gọi hàm của lớp khác với self này)
        if steering > 100 or steering < -100:
            raise ValueError("Invalid Steering Value. Between -100 and 100 (inclusive).")
        if not isinstance(speed, SpeedValue):
            if -100 <= speed <= 100:
                speed_var = SpeedPercent(speed).to_native_units(self.left_motor)
            else:
                raise Exception("Invalid Speed Percentage. Speed must be between -100 and 100)")
        else:
            speed_var = speed.to_native_units(self.left_motor)
        left_speed = speed_var
        right_speed = speed_var
        speed_factor = (50 - abs(float(steering))) / 50.0
        if steering >= 0:
            right_speed *= speed_factor
        else:
            left_speed *= speed_factor
        return (left_speed, right_speed)

    def on(self, steering, speed):
        (l, r) = self.get_speed_steering(steering, speed)
        MoveTank4.on(self, SpeedNativeUnits(l), SpeedNativeUnits(r))

    def on_for_degrees(self, steering, speed, degrees, brake=True, block=True):
        (l, r) = self.get_speed_steering(steering, speed)
        MoveTank4.on_for_degrees(self, SpeedNativeUnits(l), SpeedNativeUnits(r), degrees, brake, block)

    def on_for_rotations(self, steering, speed, rotations, brake=True, block=True):
        self.on_for_degrees(steering, speed, rotations * 360, brake, block)

    def on_for_seconds(self, steering, speed, seconds, brake=True, block=True):
        (l, r) = self.get_speed_steering(steering, speed)
        MoveTank4.on_for_seconds(self, SpeedNativeUnits(l), SpeedNativeUnits(r), seconds, brake, block)


class Drivetrain:
    def __init__(self, left_port=OUTPUT_A, right_port=OUTPUT_B, gyro_port='in3',
                 wheel_diameter=WHEEL_DIAMETER_CM, wheel_spacing=WHEEL_SPACING_CM,
                 front_left_port=None, front_right_port=None, mecanum=False):
        # Xe 4 bánh: truyền cổng bánh trước. mecanum=True mới đi ngang, đi chéo được.
        if front_left_port is not None and front_right_port is not None:
            self.tank = MoveTank4(left_port, right_port, front_left_port, front_right_port)
        else:
            self.tank = MoveTank(left_port, right_port)
        self.four_wheels = isinstance(self.tank, MoveTank4)
        self.mecanum = bool(mecanum) and self.four_wheels
        # Không có con quay (gyro_port=None): không giữ hướng, quay theo góc bánh và wheel_spacing.
        self.gyro = GyroSensor(gyro_port) if gyro_port else None
        if self.gyro is not None:
            self.gyro.float = True
        self.wheel_diameter = wheel_diameter
        self.wheel_spacing = wheel_spacing
        self.wheel_circumference = math.pi * wheel_diameter
        self.drive_velocity = 50   # % tốc độ tối đa
        self.turn_velocity = 30
        # Hướng mong muốn, cộng dồn qua các lệnh để sai số không tích lũy
        self.heading = self._angle()

    def _angle(self):
        return self.gyro.angle if self.gyro is not None else 0

    def set_drive_velocity(self, percent):
        self.drive_velocity = _clamp(abs(percent), 5, 100)

    def set_turn_velocity(self, percent):
        self.turn_velocity = _clamp(abs(percent), 5, 100)

    def _wheel_pos(self):
        return (self.tank.left_motor.position + self.tank.right_motor.position) / 2.0

    def drive_for(self, cm, velocity=None):
        vmax = self.drive_velocity if velocity is None else _clamp(abs(velocity), 5, 100)
        sign = 1 if cm >= 0 else -1
        target = abs(cm) / self.wheel_circumference * 360.0   # góc bánh cần quay (độ)
        start = self._wheel_pos()
        while True:
            done = abs(self._wheel_pos() - start)
            remaining = target - done
            if remaining <= 0.5:
                break
            # Tăng tốc dần từ 8%, giảm tốc tỉ lệ với quãng còn lại
            v = min(vmax, 8 + done * 0.15, 3 + remaining * 0.08)
            err = self._angle() - self.heading                   # dương = lệch sang phải
            corr = _clamp(err * 2.0, -15, 15)
            left = sign * v - corr
            right = sign * v + corr
            self.tank.on(_clamp(left, -100, 100), _clamp(right, -100, 100))
            time.sleep(LOOP_DELAY)
        self.tank.off(brake=True)
        time.sleep(0.3)

    def turn_for(self, degrees, velocity=None):
        vmax = self.turn_velocity if velocity is None else _clamp(abs(velocity), 5, 100)
        # Quay tại chỗ chậm hơn chạy thẳng cùng "tốc độ": trước đây ở 50 % bánh vọt lên gần 500 độ/giây trong
        # 0,1 giây và thân xe quay 48 độ trong 0,2 giây đầu, nhìn như rẽ tức thì. Nay mỗi bánh tăng tốc dần
        # và quay tối đa khoảng 230 độ/giây: 90 độ đi đều trong khoảng 0,7 giây rồi chậm lại khi gần tới góc
        # (đo bằng scripts/xe/do-quay.js).
        vmax = max(5, vmax * 0.4)
        if self.gyro is None:
            # Không có con quay: quay theo góc bánh. wheel_spacing là "khoảng cách bánh hiệu dụng"
            # (xe mecanum: 2(lx + ly), vì bánh lăn chéo 45°).
            goc_banh = abs(degrees) * self.wheel_spacing / self.wheel_diameter
            if degrees >= 0:
                self.tank.on_for_degrees(vmax, -vmax, goc_banh)
            else:
                self.tank.on_for_degrees(-vmax, vmax, goc_banh)
            time.sleep(0.3)
            return
        self.heading = self.heading + degrees
        settled = 0
        t0 = time.time()
        while time.time() - t0 < 10:
            err = self.heading - self.gyro.angle                 # dương = cần quay phải
            if abs(err) < 0.3:
                settled += 1
                self.tank.off(brake=True)
                if settled >= 5:
                    break
            else:
                settled = 0
                v = _clamp(abs(err) * 0.6, 2, vmax)
                v = min(v, 5 + (time.time() - t0) * 90)             # tăng tốc dần, không đạt tốc độ tối đa ngay
                if err > 0:
                    self.tank.on(v, -v)
                else:
                    self.tank.on(-v, v)
            time.sleep(LOOP_DELAY)
        self.tank.off(brake=True)
        time.sleep(0.3)

    def turn_right(self, degrees=90):
        self.turn_for(abs(degrees))

    def turn_left(self, degrees=90):
        self.turn_for(-abs(degrees))

    # ---------- Xe 4 bánh mecanum: đi ngang, đi chéo ----------

    def _require_mecanum(self):
        if not self.mecanum:
            raise ValueError('Xe nay khong di ngang duoc: chi xe banh mecanum moi di ngang, di cheo. '
                             'Bang Lap rap xe > Banh xe > Mecanum.')

    def _set_mecanum(self, vx, vy, w):
        """Tốc độ (%) theo trục xe: vx tới, vy sang phải, w quay phải. Giữ tỉ lệ nếu vượt 100 %."""
        a = vx - vy + w
        b = vx + vy - w
        c = vx + vy + w
        d = vx - vy - w
        m = max(abs(a), abs(b), abs(c), abs(d))
        if m > 100:
            k = 100.0 / m
            a, b, c, d = a * k, b * k, c * k, d * k
        self.tank.on4(a, b, c, d)

    def _direction(self, direction):
        th = math.radians(direction)
        cx = math.cos(th)
        cy = math.sin(th)
        n = abs(cx) + abs(cy)       # để bánh quay nhanh nhất đúng bằng tốc độ đặt
        return cx / n, cy / n

    def move_for(self, direction, cm, velocity=None):
        """Đi cm theo hướng direction (độ): 0 tới, 90 sang phải, -90 sang trái, 180 lùi, 45 chéo lên phải.

        Thân xe giữ nguyên hướng (con quay sửa). Chỉ xe mecanum; hướng 0 và 180 thì xe nào cũng đi được.
        """
        if cm < 0:
            direction = direction + 180
            cm = -cm
        d = ((direction + 180) % 360) - 180
        if not self.mecanum and (abs(d) < 0.5 or abs(abs(d) - 180) < 0.5):
            self.drive_for(cm if abs(d) < 90 else -cm, velocity)
            return
        self._require_mecanum()
        vmax = self.drive_velocity if velocity is None else _clamp(abs(velocity), 5, 100)
        cx, cy = self._direction(direction)
        k = math.sqrt(cx * cx + cy * cy)   # tốc độ thân xe / tốc độ bánh lớn nhất
        # Quãng đường thân xe tính bằng "độ bánh" (1 vòng bánh = 1 chu vi)
        target = cm / self.wheel_circumference * 360.0
        p0 = self.tank.positions()
        while True:
            p = self.tank.positions()
            da, db, dc, dd = p[0] - p0[0], p[1] - p0[1], p[2] - p0[2], p[3] - p0[3]
            sx = (da + db + dc + dd) / 4.0
            sy = (-da + db + dc - dd) / 4.0
            done = math.sqrt(sx * sx + sy * sy)
            remaining = target - done
            if remaining <= 0.5:
                break
            # Tăng, giảm tốc theo tốc độ thân xe như drive_for, rồi đổi ra tốc độ bánh
            v = min(vmax * k, 8 + done * 0.15, 3 + remaining * 0.08) / k
            err = self._angle() - self.heading
            w = -_clamp(err * 2.0, -15, 15)
            self._set_mecanum(v * cx, v * cy, w)
            time.sleep(LOOP_DELAY)
        self.tank.off(brake=True)
        time.sleep(0.3)

    def strafe_for(self, cm, velocity=None):
        """Mecanum: đi ngang sang phải cm (số âm: sang trái), thân xe không quay."""
        self.move_for(90, cm, velocity)

    def move_on(self, direction, velocity=None):
        """Mecanum: chạy mãi theo hướng direction (độ) cho đến lệnh dừng. Tăng tốc dần 0,3 s có giữ hướng."""
        d = ((direction + 180) % 360) - 180
        if not self.mecanum and not (abs(d) < 0.5 or abs(abs(d) - 180) < 0.5):
            self._require_mecanum()
        v_dich = self.drive_velocity if velocity is None else _clamp(abs(velocity), 0, 100)
        cx, cy = self._direction(direction)
        t0 = time.time()
        while time.time() - t0 < 0.3:
            v = v_dich * (0.15 + 0.85 * (time.time() - t0) / 0.3)
            w = -_clamp((self._angle() - self.heading) * 2.0, -15, 15)
            if self.four_wheels:
                self._set_mecanum(v * cx, v * cy, w)
            else:
                self.tank.on(_clamp(v * cx + w, -100, 100), _clamp(v * cx - w, -100, 100))
            time.sleep(LOOP_DELAY)
        if self.four_wheels:
            self._set_mecanum(v_dich * cx, v_dich * cy, 0)
        else:
            self.tank.on(v_dich * cx, v_dich * cx)
