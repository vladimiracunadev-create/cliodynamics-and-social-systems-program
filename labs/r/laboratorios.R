# R base: ejecutar desde la raíz del repositorio: Rscript labs/r/laboratorios.R
# El panel es ficticio y no representa países ni años reales.
panel <- read.csv("data/synthetic/panel.csv")
stopifnot(all(panel$origin == "SYNTHETIC"),
          !anyDuplicated(panel[c("society", "step")]))
cat("Filas:", nrow(panel), "\n")
# B02: faltantes
x <- c(1,0,NA,NA)
cat("Casos completos:", mean(x,na.rm=TRUE), "\n")
cat("Límites:", sum(x,na.rm=TRUE)/length(x),
    (sum(x,na.rm=TRUE)+sum(is.na(x)))/length(x), "\n")
# B03: Gini y crecimiento
gini <- function(x) {
  stopifnot(length(x)>0, all(is.finite(x)), min(x)>=0, sum(x)>0)
  x <- sort(x); n <- length(x)
  2*sum(seq_len(n)*x)/(n*sum(x))-(n+1)/n
}
cat("Gini:", gini(c(10,10,30)), "\n")
cat("Población:", 10000*1.02^10, "\n")
# B04/B12: etiqueta futura por sociedad, sin fuga temporal
panel <- panel[order(panel$society,panel$step),]
panel$target <- ave(panel$pressure_simulated, panel$society,
                    FUN=function(a) c(a[-1],NA))
train <- subset(panel,step<=40 & !is.na(target))
test <- subset(panel,step>=41 & !is.na(target))
model <- lm(target ~ pressure_simulated + unemployment_pct + real_wage_index +
              competition_ratio + debt_gdp,data=train)
p <- predict(model,newdata=test)
cat("MAE modelo:",mean(abs(test$target-p)), "\n")
cat("MAE persistencia:",mean(abs(test$target-test$pressure_simulated)), "\n")
# B09: Euler explícito, convergencia
euler <- function(p0,r,K,h,steps) {
  p <- p0; values <- p
  for (i in seq_len(steps)) { p <- p+h*r*p*(1-p/K); values <- c(values,p) }
  values
}
for (h in c(.5,.25,.125)) {
  exact <- 1000/(1+9*exp(-.25*10))
  cat("h:",h,"error:",abs(tail(euler(100,.25,1000,h,10/h),1)-exact),"\n")
}
dir.create("outputs",showWarnings=FALSE)
png("outputs/r_population.png",width=900,height=500)
g <- subset(panel,society=="FIC-01")
plot(g$step,g$population,type="l",xlab="Paso ficticio",ylab="Población",main="Ejemplo sintético")
dev.off()
