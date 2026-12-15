package ma.estk.gridlock3d.model;

import java.util.ArrayList;
import java.util.List;
import java.util.Objects;

/**
 * Classe abstraite représentant un véhicule sur la grille 6 × 6.
 * Démontre les principes POO : encapsulation, abstraction, héritage et polymorphisme.
 */
public abstract class Vehicle {

    private final char id;
    private final int length;
    private final Orientation orientation;
    private int row;
    private int col;

    protected Vehicle(char id, int row, int col, int length, Orientation orientation) {
        this.id = Character.toUpperCase(id);
        this.row = row;
        this.col = col;
        this.length = length;
        this.orientation = Objects.requireNonNull(orientation, "orientation");
    }

    public char getId() {
        return id;
    }

    public int getRow() {
        return row;
    }

    public int getCol() {
        return col;
    }

    public int getLength() {
        return length;
    }

    public Orientation getOrientation() {
        return orientation;
    }

    /**
     * Retourne la coordonnée mobile le long de l'axe du véhicule (col si horizontal, row si vertical).
     */
    public int getAxisPosition() {
        return orientation == Orientation.HORIZONTAL ? col : row;
    }

    public void setPosition(int row, int col) {
        this.row = row;
        this.col = col;
    }

    public void moveBy(int delta) {
        if (orientation == Orientation.HORIZONTAL) {
            this.col += delta;
        } else {
            this.row += delta;
        }
    }

    public boolean occupies(int r, int c) {
        if (orientation == Orientation.HORIZONTAL) {
            return r == row && c >= col && c < col + length;
        }
        return c == col && r >= row && r < row + length;
    }

    public List<Position> getCells() {
        List<Position> cells = new ArrayList<>(length);
        for (int i = 0; i < length; i++) {
            if (orientation == Orientation.HORIZONTAL) {
                cells.add(new Position(row, col + i));
            } else {
                cells.add(new Position(row + i, col));
            }
        }
        return cells;
    }

    public boolean isTarget() {
        return false;
    }

    /**
     * Crée une copie profonde de ce véhicule (polymorphisme).
     */
    public abstract Vehicle copy();

    /**
     * Retourne le libellé de catégorie du véhicule (ex. "Voiture", "Camion", "Voiture cible").
     */
    public abstract String getTypeLabel();

    @Override
    public boolean equals(Object o) {
        if (this == o) return true;
        if (!(o instanceof Vehicle other)) return false;
        return id == other.id
                && length == other.length
                && row == other.row
                && col == other.col
                && orientation == other.orientation;
    }

    @Override
    public int hashCode() {
        return Objects.hash(id, length, orientation, row, col);
    }

    @Override
    public String toString() {
        return getClass().getSimpleName() + "[" + id + " @(" + row + "," + col + ") "
                + orientation + " len=" + length + "]";
    }
}
