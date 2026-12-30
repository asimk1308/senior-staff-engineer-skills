import java.math.BigDecimal;
import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.SQLException;
import javax.sql.DataSource;

/** Records refunds against orders. */
public class Refunds {
    private final DataSource dataSource;

    public Refunds(DataSource dataSource) {
        this.dataSource = dataSource;
    }

    public void record(long orderId, BigDecimal amount) throws SQLException {
        try (Connection connection = dataSource.getConnection();
             PreparedStatement statement = connection.prepareStatement(
                     "INSERT INTO refund (order_id, amount) VALUES (?, ?)")) {
            statement.setLong(1, orderId);
            statement.setBigDecimal(2, amount);
            statement.executeUpdate();
        }
    }
}
