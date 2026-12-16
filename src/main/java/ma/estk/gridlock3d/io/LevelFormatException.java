package ma.estk.gridlock3d.io;

/**
 * Exception levée lorsqu'un fichier de niveau (.lvl) est mal formé ou invalide.
 */
public class LevelFormatException extends Exception {

    public LevelFormatException(String message) {
        super(message);
    }

    public LevelFormatException(String message, Throwable cause) {
        super(message, cause);
    }
}
