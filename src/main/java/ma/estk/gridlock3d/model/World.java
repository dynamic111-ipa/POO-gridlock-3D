package ma.estk.gridlock3d.model;

/**
 * Mondes disponibles dans Gridlock 3D.
 */
public enum World {
    GARDEN("Jardin verdoyant", 1, 10),
    TOWN("Petite ville", 11, 20);

    private final String displayName;
    private final int firstLevelId;
    private final int lastLevelId;

    World(String displayName, int firstLevelId, int lastLevelId) {
        this.displayName = displayName;
        this.firstLevelId = firstLevelId;
        this.lastLevelId = lastLevelId;
    }

    public String getDisplayName() {
        return displayName;
    }

    public int getFirstLevelId() {
        return firstLevelId;
    }

    public int getLastLevelId() {
        return lastLevelId;
    }

    public static World fromString(String value) {
        if (value == null) {
            throw new IllegalArgumentException("Le nom du monde ne peut pas être vide.");
        }
        return switch (value.trim().toUpperCase()) {
            case "GARDEN", "JARDIN" -> GARDEN;
            case "TOWN", "VILLE", "PETITE VILLE" -> TOWN;
            default -> throw new IllegalArgumentException("Monde inconnu : " + value);
        };
    }
}
