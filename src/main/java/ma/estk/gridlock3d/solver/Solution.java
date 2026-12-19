package ma.estk.gridlock3d.solver;

import ma.estk.gridlock3d.model.Move;

import java.util.List;
import java.util.Optional;

/**
 * Résultat d'une résolution BFS : liste ordonnée des coups optimaux.
 */
public record Solution(List<Move> moves) {

    public Solution {
        moves = List.copyOf(moves);
    }

    public int optimalMoves() {
        return moves.size();
    }

    public Optional<Move> firstMove() {
        return moves.isEmpty() ? Optional.empty() : Optional.of(moves.get(0));
    }
}
