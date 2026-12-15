package ma.estk.gridlock3d.model;

/**
 * Directions cardinales sur la grille 6 × 6.
 */
public enum Direction {
    UP(-1, 0, Orientation.VERTICAL, -1),
    DOWN(1, 0, Orientation.VERTICAL, 1),
    LEFT(0, -1, Orientation.HORIZONTAL, -1),
    RIGHT(0, 1, Orientation.HORIZONTAL, 1);

    private final int dRow;
    private final int dCol;
    private final Orientation orientation;
    private final int deltaSign;

    Direction(int dRow, int dCol, Orientation orientation, int deltaSign) {
        this.dRow = dRow;
        this.dCol = dCol;
        this.orientation = orientation;
        this.deltaSign = deltaSign;
    }

    public int dRow() {
        return dRow;
    }

    public int dCol() {
        return dCol;
    }

    public Orientation orientation() {
        return orientation;
    }

    public int deltaSign() {
        return deltaSign;
    }

    /**
     * Convertit un vecteur (dx, dz) en monde 3D vers la direction de grille la plus proche.
     * En scène 3D : +X = RIGHT (col+), -X = LEFT (col-), +Z = DOWN (row+), -Z = UP (row-).
     */
    public static Direction fromWorldVector(float worldX, float worldZ) {
        if (Math.abs(worldX) >= Math.abs(worldZ)) {
            return worldX >= 0f ? RIGHT : LEFT;
        }
        return worldZ >= 0f ? DOWN : UP;
    }
}
