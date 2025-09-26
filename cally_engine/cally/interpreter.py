import cally_core

def run_cally_script(source):
    lines = source.splitlines()
    for line in lines:
        line = line.strip()
        if line.startswith('say '):
            msg = line[4:].strip().strip('"')
            print(msg)
        elif line.startswith('render '):
            # Example: render sprite1 at 100,200
            parts = line.split()
            if len(parts) >= 4 and parts[2] == 'at':
                name = parts[1]
                coords = parts[3].split(',')
                if len(coords) == 2:
                    x, y = float(coords[0]), float(coords[1])
                    cally_core.render_sprite(name, x, y)
        elif line.startswith('collision '):
            # Example: collision x1,y1,w1,h1 x2,y2,w2,h2
            parts = line.split()
            if len(parts) == 3:
                box1 = [float(v) for v in parts[1].split(',')]
                box2 = [float(v) for v in parts[2].split(',')]
                result = cally_core.check_collision(*box1, *box2)
                print(f"Collision: {result}")
        elif line.startswith('event '):
            event = line[6:].strip()
            cally_core.handle_event(event)
        elif line.startswith('input '):
            key = line[6:].strip()
            pressed = cally_core.get_input(key)
            print(f"Input {key}: {pressed}")
        else:
            print(f"[Cally] Unknown command: {line}")