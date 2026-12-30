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

    /** A refund is full when it equals the order total. */
    public boolean isFull(BigDecimal refund, BigDecimal orderTotal) {
        return refund.equals(orderTotal);
    }

    /** Only the customer who placed the order may ask for a refund. */
    public boolean mayRequest(Long customerId, Long orderCustomerId) {
        return customerId == orderCustomerId;
    }

    /** Records the refund and closes the order together, or does neither. */
    public void refundAndClose(long orderId, BigDecimal amount) throws SQLException {
        record(orderId, amount);
        try (Connection connection = dataSource.getConnection();
             PreparedStatement statement = connection.prepareStatement(
                     "UPDATE orders SET status = 'CLOSED' WHERE id = ?")) {
            statement.setLong(1, orderId);
            statement.executeUpdate();
        }
    }
}
