
from math import inf


def manhattan(pos1, pos2):
    return abs(pos1[0] - pos2[0]) + abs(pos1[1] - pos2[1])


def guardian_successors(problem, guardian_pos):
    r, c = guardian_pos

    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1),
    ]

    moves = []

    for dr, dc in directions:
        nr, nc = r + dr, c + dc

        if 0 <= nr < problem.rows and 0 <= nc < problem.cols:
            if problem.grid[nr][nc] != "#":
                moves.append((nr, nc))

    return moves if moves else [guardian_pos]


def get_guardian_start(problem, player_pos):
    candidates = []

    for r in range(problem.rows):
        for c in range(problem.cols):
            if problem.grid[r][c] != "#" and (r, c) != player_pos:
                candidates.append((r, c))

    return max(
        candidates,
        key=lambda pos: manhattan(player_pos, pos)
    )


def evaluate_state(problem, player_state, guardian_pos):
    player_pos = (player_state[0], player_state[1])

    exit_distance = manhattan(
        player_pos,
        problem.exit_pos
    )

    guardian_distance = manhattan(
        player_pos,
        guardian_pos
    )

    return -4 * exit_distance + 2 * guardian_distance


def minimax(
    problem,
    player_state,
    guardian_pos,
    depth,
    maximizing,
    alpha=-inf,
    beta=inf,
):
    player_pos = (player_state[0], player_state[1])

    # Guardian catches the player
    if player_pos == guardian_pos:
        return -10000, None

    # Player reaches the exit
    if problem.is_goal(player_state):
        return 10000, None

    # Depth limit reached
    if depth == 0:
        return evaluate_state(
            problem, player_state, guardian_pos
        ), None

    if maximizing:
        best_score = -inf
        best_move = None

        successors = problem.get_successors(player_state)

        if not successors:
            return -10000, None

        for action, next_state, _cost in successors:
            score, _ = minimax(
                problem,
                next_state,
                guardian_pos,
                depth - 1,
                False,
                alpha,
                beta,
            )

            if score > best_score:
                best_score = score
                best_move = (action, next_state)

            alpha = max(alpha, best_score)

            if beta <= alpha:
                break

        return best_score, best_move

    else:
        best_score = inf
        best_move = None

        moves = guardian_successors(
            problem, guardian_pos
        )

        for next_pos in moves:
            score, _ = minimax(
                problem,
                player_state,
                next_pos,
                depth - 1,
                True,
                alpha,
                beta,
            )

            if score < best_score:
                best_score = score
                best_move = next_pos

            beta = min(beta, best_score)

            if beta <= alpha:
                break

        return best_score, best_move


def choose_player_move(problem, player_state, guardian_pos, depth=4):
    score, move = minimax(
        problem,
        player_state,
        guardian_pos,
        depth,
        True,
    )

    if move is None:
        return None, None, score

    action, next_state = move

    return action, next_state, score


def choose_guardian_move(problem, player_state, guardian_pos, depth=4):
    _, move = minimax(
        problem,
        player_state,
        guardian_pos,
        depth,
        False,
    )

    return move if move is not None else guardian_pos


def run_minimax_game(problem, depth=4, max_turns=120):
    player_state = problem.get_initial_state()

    guardian_pos = get_guardian_start(
        problem,
        (player_state[0], player_state[1])
    )

    history = []

    def save_frame(turn, message):
        history.append({
            "player_state": player_state,
            "guardian_pos": guardian_pos,
            "turn": turn,
            "message": message,
        })

    save_frame(0, "Game Started")

    result = "Turn Limit Reached"
    turns = 0

    for turn in range(1, max_turns + 1):
        turns = turn

        # MAX: Player chooses a move
        action, next_state, _ = choose_player_move(
            problem,
            player_state,
            guardian_pos,
            depth,
        )

        if next_state is None:
            result = "Player Has No Legal Moves"
            save_frame(turn, result)
            break

        player_state = next_state

        save_frame(turn, f"Player: {action}")

        player_pos = (player_state[0], player_state[1])

        if player_pos == guardian_pos:
            result = "Guardian Wins"
            break

        if problem.is_goal(player_state):
            result = "Player Wins"
            break

        # MIN: Guardian chooses a move
        guardian_pos = choose_guardian_move(
            problem,
            player_state,
            guardian_pos,
            depth,
        )

        save_frame(turn, "Guardian Moves")

        player_pos = (player_state[0], player_state[1])

        if player_pos == guardian_pos:
            result = "Guardian Wins"
            break

        if problem.is_goal(player_state):
            result = "Player Wins"
            break

    history[-1]["message"] = result

    return {
        "history": history,
        "result": result,
        "turns": turns,
    }
