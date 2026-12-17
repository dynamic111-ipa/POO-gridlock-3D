package ma.estk.gridlock3d;

import ma.estk.gridlock3d.model.Board;
import ma.estk.gridlock3d.model.Car;
import ma.estk.gridlock3d.model.GameSession;
import ma.estk.gridlock3d.model.Level;
import ma.estk.gridlock3d.model.Move;
import ma.estk.gridlock3d.model.Orientation;
import ma.estk.gridlock3d.model.TargetCar;
import ma.estk.gridlock3d.model.Truck;
import ma.estk.gridlock3d.model.World;
import org.junit.jupiter.api.Test;

import java.time.Clock;
import java.time.Instant;
import java.time.ZoneId;
import java.util.List;
import java.util.concurrent.atomic.AtomicInteger;

import static org.junit.jupiter.api.Assertions.*;

class BoardTest {

    @Test
    void referenceBoardBoundsAndSliding() {
        String grid = ""
                + "AAA..."
                + "...BCC"
                + "DRRB.E"
                + "D..B.E"
                + "F.GG.E"
                + "FHH...";
        Board board = Board.fromGridString(grid);

        assertEquals(grid, board.toGridString());
        assertFalse(board.isSolved());
        assertFalse(board.isExitPathClear());

        var g = board.getVehicleById('G');
        assertNotNull(g);
        assertEquals(-1, board.getMinDelta(g));
        assertEquals(1, board.getMaxDelta(g));

        var b = board.getVehicleById('B');
        assertNotNull(b);
        assertEquals(-1, board.getMinDelta(b));
        assertEquals(0, board.getMaxDelta(b)); // Bloqué par G en bas

        // Une fois G déplacé à gauche, B peut descendre de 2 cases
        board.applyMove(new Move('G', -1));
        assertEquals(2, board.getMaxDelta(b));

        assertFalse(board.canMove('R', 1));
        assertFalse(board.canMove('R', -1)); // Bloqué par D à gauche

        // Après B+2 et E+1, R peut avancer jusqu'à la sortie (+3)
        board.applyMove(new Move('B', 2));
        board.applyMove(new Move('E', 1));
        assertTrue(board.canMove('R', 3));
    }

    @Test
    void deepCopyAndLegalMovesAreConsistent() {
        Board board = new Board(List.of(
                new TargetCar(2, 1),
                new Truck('A', 1, 3, Orientation.VERTICAL)
        ));
        Board copy = board.copy();
        copy.applyMove(new Move('A', 1));

        assertEquals(1, board.getVehicleById('A').getRow());
        assertEquals(2, copy.getVehicleById('A').getRow());
        assertFalse(board.legalMoves().isEmpty());
    }

    @Test
    void gameSessionCountsMovesAndTriggersVictoryWhenPathClear() {
        Board board = new Board(List.of(
                new TargetCar(2, 1),
                new Car('A', 2, 4, Orientation.VERTICAL)
        ));
        Level level = new Level(1, "Test", World.GARDEN, 15, 30, board, 2, "test");

        MutableClock clock = new MutableClock(10_000L);
        GameSession session = new GameSession(level, clock);

        assertEquals(0L, session.getElapsedMs());
        session.selectVehicle('A');
        assertTrue(session.isTimerStarted());

        clock.advance(4_500L);
        assertTrue(session.tryMove('A', -2)); // dégage la ligne 2 -> voie libre !
        assertEquals(1, session.getMoveCount());
        assertTrue(session.isWon());
        assertEquals(4_500L, session.getElapsedMs());
    }

    @Test
    void undoRestoresPreviousState() {
        Board board = new Board(List.of(
                new TargetCar(2, 0),
                new Truck('A', 0, 3, Orientation.VERTICAL)
        ));
        Level level = new Level(1, "UndoTest", World.GARDEN, 20, 40, board, 2, "test");
        GameSession session = new GameSession(level);

        assertTrue(session.tryMove('R', 1));
        assertEquals(1, session.getMoveCount());
        assertEquals(1, session.getBoard().getTargetCar().getCol());

        assertTrue(session.undo().isPresent());
        assertEquals(0, session.getMoveCount());
        assertEquals(0, session.getBoard().getTargetCar().getCol());
    }

    @Test
    void rejectsOverlappingOrMisalignedVehicles() {
        assertThrows(IllegalArgumentException.class, () -> new Board(List.of(
                new TargetCar(2, 1),
                new Car('A', 2, 2, Orientation.VERTICAL)
        )));
        assertThrows(IllegalArgumentException.class, () -> Board.fromGridString("INVALID"));
    }

    private static final class MutableClock extends Clock {
        private long nowMs;

        MutableClock(long initialMs) {
            this.nowMs = initialMs;
        }

        void advance(long ms) {
            this.nowMs += ms;
        }

        @Override
        public ZoneId getZone() {
            return ZoneId.of("UTC");
        }

        @Override
        public Clock withZone(ZoneId zone) {
            return this;
        }

        @Override
        public Instant instant() {
            return Instant.ofEpochMilli(nowMs);
        }

        @Override
        public long millis() {
            return nowMs;
        }
    }
}
