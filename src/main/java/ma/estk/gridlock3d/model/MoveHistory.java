package ma.estk.gridlock3d.model;

import java.util.ArrayDeque;
import java.util.Deque;
import java.util.Optional;

/**
 * Historique des coups joués permettant d'annuler (Ctrl + Z).
 */
public class MoveHistory {

    private final Deque<Move> stack = new ArrayDeque<>();

    public void push(Move move) {
        if (move != null) {
            stack.push(move);
        }
    }

    public Optional<Move> pop() {
        return stack.isEmpty() ? Optional.empty() : Optional.of(stack.pop());
    }

    public boolean canUndo() {
        return !stack.isEmpty();
    }

    public int size() {
        return stack.size();
    }

    public void clear() {
        stack.clear();
    }
}
