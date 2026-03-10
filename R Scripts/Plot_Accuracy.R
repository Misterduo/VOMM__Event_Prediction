# Load ggplot2 library
library(ggplot2)

# Read data from CSV file
#accuracy_results <- read.csv("D:/Code_Projects/Checking Videos/venv/accuracy_results_medium.csv", sep = ",")

accuracy_results <- read.csv("D:/Code_Projects/Checking Videos/venv/accuracy_results_rim.csv", sep = ",")

# Drop rows where accuracy is 0
accuracy_results <- subset(accuracy_results, Accuracy != 0)

# Convert Accuracy to percentage
accuracy_results$Accuracy <- accuracy_results$Accuracy * 100

# ---------------------------------------- SCATTERPLOT --------------------------------------------

# Create scatterplot
ggplot(accuracy_results, aes(x = L, y = Order, fill = Accuracy)) +
  geom_tile() +
  geom_text(aes(label = paste0(round(Accuracy, 2), "%")), color = "black", size = 3) +
  labs(title = "Accuracy (%) vs. L vs. Order",
       x = "L", y = "Order",
       fill = "Accuracy (%)") +
  scale_fill_gradient(low = "white", high = "blue") +
  scale_x_continuous(breaks = seq(min(accuracy_results$L), max(accuracy_results$L), by = 1)) +
  scale_y_continuous(breaks = seq(min(accuracy_results$Order), max(accuracy_results$Order), by = 1)) +
  theme_minimal()

# Compute percentage change compared to (Order - 1, L - 1)
accuracy_results$Perc_Change <- NA
for (i in 1:nrow(accuracy_results)) {
  current_row <- accuracy_results[i, ]
  prev_row <- subset(accuracy_results, Order == (current_row$Order - 1) & L == (current_row$L - 1))
  if (nrow(prev_row) == 1) {
    accuracy_results$Perc_Change[i] <- ((current_row$Accuracy - prev_row$Accuracy) / prev_row$Accuracy) * 100
  }
}

# Remove rows with NA percentage change
accuracy_results <- subset(accuracy_results, !is.na(Perc_Change))

# Create scatterplot for percentage change
ggplot(accuracy_results, aes(x = L, y = Order, fill = Perc_Change)) +
  geom_tile() +
  geom_text(aes(label = paste0(round(Perc_Change, 2), "%")), color = "black", size = 3) +
  labs(title = "Percentage Change in Accuracy (%) vs. L vs. Order",
       x = "L", y = "Order",
       fill = "Percentage Change (%)") +
  scale_fill_gradient(low = "white", high = "red") +
  scale_x_continuous(breaks = seq(min(accuracy_results$L), max(accuracy_results$L), by = 1)) +
  scale_y_continuous(breaks = seq(min(accuracy_results$Order), max(accuracy_results$Order), by = 1)) +
  theme_minimal()

# ---------------------------------------- AVERAGE L --------------------------------------------

# Calculate average accuracy for each L value
average_accuracy_l <- aggregate(Accuracy ~ L, data = accuracy_results, FUN = mean)

# Graph of Accuracy vs. L with custom x-axis breaks
ggplot(average_accuracy_l, aes(x = L, y = Accuracy)) +
  geom_point() +
  labs(title = "Average Accuracy vs. L",
       x = "L",
       y = "Average Accuracy (%)") +
  scale_x_continuous(breaks = seq(min(average_accuracy_l$L), max(average_accuracy_l$L), by = 1)) +
  theme_minimal()

# Calculate percentage change in average accuracy compared to previous L value
average_accuracy_l$Perc_Change <- c(NA, diff(average_accuracy_l$Accuracy) / head(average_accuracy_l$Accuracy, -1) * 100)

# Remove rows with NA percentage change
average_accuracy_l <- subset(average_accuracy_l, !is.na(Perc_Change))

# Plot the percentage change in average accuracy vs. L with custom x-axis breaks
ggplot(average_accuracy_l, aes(x = L, y = Perc_Change)) +
  geom_point() +
  geom_line() +
  labs(title = "Percentage Change in Average Accuracy vs. L",
       x = "L",
       y = "Percentage Change (%)") +
  scale_x_continuous(breaks = seq(min(average_accuracy_l$L), max(average_accuracy_l$L), by = 1)) +
  theme_minimal()

# -------------------------------------- AVERAGE ORDER ------------------------------------------

# Calculate average accuracy for each Order value
average_accuracy_or <- aggregate(Accuracy ~ Order, data = accuracy_results, FUN = mean)

# Plot the average accuracy vs. Order with custom x-axis breaks
ggplot(average_accuracy_or, aes(x = Order, y = Accuracy)) +
  geom_point() +
  labs(title = "Average Accuracy vs. Order",
       x = "Order",
       y = "Average Accuracy (%)") +
  scale_x_continuous(breaks = seq(min(average_accuracy_or$Order), max(average_accuracy_or$Order), by = 1)) +
  theme_minimal()

# Calculate percentage change in average accuracy compared to previous Order value
average_accuracy_or$Perc_Change <- c(NA, diff(average_accuracy_or$Accuracy) / head(average_accuracy_or$Accuracy, -1) * 100)

# Remove rows with NA percentage change
average_accuracy_or <- subset(average_accuracy_or, !is.na(Perc_Change))

# Plot the percentage change in average accuracy vs. Order with custom x-axis breaks
ggplot(average_accuracy_or, aes(x = Order, y = Perc_Change)) +
  geom_point() +
  geom_line() +
  labs(title = "Percentage Change in Average Accuracy vs. Order",
       x = "Order",
       y = "Percentage Change (%)") +
  scale_x_continuous(breaks = seq(min(average_accuracy_or$Order), max(average_accuracy_or$Order), by = 1)) +
  theme_minimal()

# -------------------------------------- ELBOW POINT ------------------------------------------

# Function to find the elbow point
find_elbow <- function(x, y) {
  n <- length(x)
  start <- c(x[1], y[1])
  end <- c(x[n], y[n])
  line_vec <- end - start
  line_vec <- line_vec / sqrt(sum(line_vec^2))
  
  distances <- numeric(n)
  for (i in 1:n) {
    point <- c(x[i], y[i])
    proj <- sum((point - start) * line_vec) * line_vec + start
    distances[i] <- sqrt(sum((point - proj)^2))
  }
  
  elbow_index <- which.max(distances)
  return(elbow_index)
}

# Identify the elbow point for L
elbow_index_L <- find_elbow(average_accuracy_l$L, average_accuracy_l$Perc_Change)
best_L <- average_accuracy_l$L[elbow_index_L]
print(paste("Best L based on elbow method:", best_L))

# Plot the percentage change in average accuracy vs. L with custom x-axis breaks
ggplot(average_accuracy_l, aes(x = L, y = Perc_Change)) +
  geom_point() +
  geom_line() +
  geom_vline(xintercept = best_L, linetype = "dashed", color = "red") +
  labs(title = "Percentage Change in Average Accuracy vs. L",
       x = "L",
       y = "Percentage Change (%)") +
  scale_x_continuous(breaks = seq(min(average_accuracy_l$L), max(average_accuracy_l$L), by = 1)) +
  theme_minimal()

# Identify the elbow point for Order
elbow_index_Order <- find_elbow(average_accuracy_or$Order, average_accuracy_or$Perc_Change)
best_Order <- average_accuracy_or$Order[elbow_index_Order]
print(paste("Best Order based on elbow method:", best_Order))

# Plot the percentage change in average accuracy vs. Order with custom x-axis breaks
ggplot(average_accuracy_or, aes(x = Order, y = Perc_Change)) +
  geom_point() +
  geom_line() +
  geom_vline(xintercept = best_Order, linetype = "dashed", color = "red") +
  labs(title = "Percentage Change in Average Accuracy vs. Order",
       x = "Order",
       y = "Percentage Change (%)") +
  scale_x_continuous(breaks = seq(min(average_accuracy_or$Order), max(average_accuracy_or$Order), by = 1)) +
  theme_minimal()