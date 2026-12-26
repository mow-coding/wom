# SPDX-License-Identifier: Apache-2.0
# Base R. Every table is aggregated or a collection of printed estimates.
x <- read.delim("inputs.tsv", colClasses="character", quote="", na.strings="NA")
stopifnot(!anyDuplicated(x[c("group","key")]))
at <- function(g) x[x$group==g,,drop=FALSE]
keys <- function(g) at(g)$key
row <- function(g,k=0) {
  block <- at(g)
  z <- block[block$key==k,-(1:2),drop=FALSE]
  stopifnot(nrow(z)==1)
  unname(unlist(z))
}
numbers <- function(g,k=0,cols=1:12) as.numeric(row(g,k)[cols])
outputs <- c("key\tvalues")
fmt <- function(v) {
  if(is.logical(v)) v <- as.integer(v)
  if(is.numeric(v)) return(ifelse(is.na(v),"NA",sprintf("%.13g",v)))
  as.character(v)
}
emit <- function(k,...) {
  v <- unlist(lapply(list(...),fmt))
  outputs <<- c(outputs,paste(k,paste(v,collapse="|"),sep="\t"))
}
tag <- function(...) paste(...,sep="/")

# A1. Differences are in hundredths of a point. Check the identity of the
# two difference-of-differences before taking absolute values.
compare <- function(v) {
  stopifnot(length(v)==4,all(is.finite(v)),v[2]-v[1]==v[4]-v[3],
            diff(range(c(0,v[1],v[3],v[3]+v[2])))<=1000)
  a <- abs(v[1:2]); b <- abs(v[3:4])
  c(mean(a)-mean(b),min(a)>max(b))
}
for(k in keys("gaps")) emit(tag("H28",k),compare(numbers("gaps",k,1:4)))
for(k in unique(sub("/[MF]$","",keys("gaps")))) {
  v <- (numbers("gaps",tag(k,"M"),1:4)+numbers("gaps",tag(k,"F"),1:4))/2
  emit(tag("H28",k,"equal"),compare(v))
}
stopifnot(all(compare(c(5,5,10,10))==c(-5,0)),all(compare(rep(0,4))==0))

# A2. Sufficient rest takes precedence. Printed responses 1..3 count as passing.
rest <- function(enough,barrier,u,v) {
  stopifnot(is.logical(enough),is.logical(barrier),all(is.na(c(u,v))|c(u,v)%in%1:5))
  if(isTRUE(enough)) return("rested")
  if(is.na(enough)||!isTRUE(barrier)||anyNA(c(u,v))) return(NA_character_)
  c("risk","border","insufficient")[1+sum(c(u,v)<=3)]
}
counts <- c(rested=0,insufficient=0,border=0,risk=0)
for(i in 0:1) {
  w <- numbers("capacity",i,1:3)
  for(j in 1:3) {
    # Illustrative representatives of the 2/1/0 capacity columns.
    key <- rest(i==0,i==1,c(3,3,4)[j],c(3,4,4)[j])
    counts[key] <- counts[key]+w[j]
  }
}
stopifnot(sum(counts)==1500,rest(TRUE,NA,NA,NA)=="rested",is.na(rest(FALSE,TRUE,NA,4)))
emit("H29/groups",counts,round(counts*1000/sum(counts)))
emit("H29/gap",-diff(numbers("risk","low_high",1:2)))
for(k in keys("strata")) {
  v <- numbers("strata",k,1:5)
  emit(tag("H29",k),v[1]-v[5],v[4]-v[5],v[4]-v[1],v[3]-v[1],v[4]-v[2])
}

# A3. Weight each site equally. Do not substitute zero for a missing count.
s <- at("sites")
stopifnot(setequal(as.integer(s$key),1:26),all(as.numeric(s$v3)%in%0:6))
for(case in c("raw","combined")) {
  group <- s$v1
  if(case=="combined") group[group=="center"] <- "high"
  for(place in unique(group)) {
    i <- group==place
    n <- as.numeric(s$v2[i]); types <- as.numeric(s$v3[i])
    known <- sum(n,na.rm=TRUE); missing <- sum(is.na(n))
    avg <- mean(n)
    if(case=="combined" && place=="park") {
      stopifnot(15>=known+missing)
      avg <- 15/length(n)
    }
    emit(tag("H15",case,place),length(n),sum(types),mean(types),sum(types>=3),known,missing,avg)
  }
}

# A4. Page 12 codes better health as 1, worse as 5. Code direction affects
# interpretation, never the sign printed in the model table.
direction <- function(b,good,bad) {
  stopifnot(length(b)==1,is.finite(b),good!=bad)
  delta <- sign(b)*sign(bad-good)
  if(delta==0) "unchanged" else if(delta>0) "health_worse" else "health_better"
}
main <- numbers("health","main",1:3)
emit("H26/main",main,if(main[1]>0) "exercise_up" else "exercise_not_up",
     if(main[2]>0) "depression_up" else "depression_not_up",direction(main[3],1,5))
stopifnot(direction(-main[3],1,5)=="health_better",direction(main[3],5,1)=="health_better",
          direction(0,1,5)=="unchanged")
a <- numbers("health","retired",2)
b <- numbers("health","seeker",2)
emit("H26/restricted",a,b,b-a)

# A5. Distinct denominators for change, growth, ratio and absolute gap.
safe_div <- function(a,b) ifelse(b==0,NA_real_,a/b)
before <- numbers("care",1999,1:2); after <- numbers("care",2014,1:2)
stopifnot(all(c(before,after)>=0 & c(before,after)<=168),is.na(safe_div(1,0)))
emit("H27/change",after-before)
emit("H27/growth",safe_div(after-before,before))
emit("H27/ratio",safe_div(c(before[2],after[2]),c(before[1],after[1])))
emit("H27/gap",diff(before),diff(after))

# A6. Compare markings within the table. Path coefficients are on another scale.
for(k in keys("marital")) {
  v <- numbers("marital",k,1:8)
  stopifnot(all(v[1:4]>0))
  flag <- if(all(is.na(v[5:8]))) "reference" else paste(ifelse(v[c(5,8)]>0,"marked","unmarked"),collapse="_")
  emit(tag("H04",k),v[1:4],flag)
}
for(k in keys("paths")) {
  v <- numbers("paths",k,1:6)
  residual <- v[3]-sum(v[1:2])
  stopifnot(abs(residual)<=.0015)
  emit(tag("H04","paths",k),v,round(residual,6))
}

# P1. Separate estimates from marks. No between-group test is inferred.
v <- at("H01")
marks <- v$v2!="_"
positive <- as.numeric(v$v1)>0 & marks
compatible <- all(positive[2:3])
emit("H01/marks",marks[1],positive[2:4],if(compatible) TRUE else NA,if(compatible) FALSE else NA)
for(k in keys("H03")) {
  v <- numbers("H03",k,1:6)
  emit(tag("H03",k),v[1]<0&&v[2]<0&&v[3]>0,v[3]+v[4],v[5]<0,v[6]>0)
}
emit("H03/family",diff(numbers("family",0,1:2)))
for(k in keys("H07")) {
  v <- numbers("H07",k,1:4)
  delta <- v[c(2,4)]-v[c(1,3)]
  emit(tag("H07",k),delta,abs(delta[2])>abs(delta[1]))
}
emit("H07/lost",numbers("lost",0,1:3),NA)
v <- numbers("H10",0,1:5)
stopifnot(all(v[1:3]==c(5,3,5)))
emit("H10/dimensions",sum(v[1:3]),v[4]>0&&v[5]<0,max(abs(v[4:5]))<1,"PRQ","NRQ","shared_activities")
for(k in unique(sub("^[MF]/","",keys("H13")))) {
  m <- row("H13",tag("M",k)); f <- row("H13",tag("F",k))
  if(endsWith(k,"IRR")) stopifnot(all(as.numeric(c(m[1],f[1]))>0))
  emit(tag("H13",k),m[2],f[2],NA)
}
for(k in keys("H16")) {
  v <- row("H16",k)
  emit(tag("H16",k),as.numeric(v[1])<0,v[2]!="_",v[3])
}
for(k in keys("H22")) {
  v <- row("H22",k)
  b <- as.numeric(v[seq(1,9,2)])
  marks <- v[seq(2,10,2)]
  signed <- function(include_plus) {
    use <- startsWith(marks,"*")|(marks=="+"&include_plus)
    c(any(b[use]<0),any(b[use]>0))
  }
  emit(tag("H22",k),signed(FALSE),signed(TRUE),v[11])
}
verdict <- as.numeric(at("H22")$v11)
emit("H22/verdict",sum(verdict==1,na.rm=TRUE),sum(verdict==0,na.rm=TRUE))
age <- row("age")
emit("H24/age",age[1]!=age[2],NA)
for(k in keys("H24")) {
  v <- matrix(row("H24",k),ncol=3,byrow=TRUE)
  terms <- v[v[,3]!="_",1]
  emit(tag("H24",k),if(length(terms)) terms else "none")
}
for(k in keys("H30")) {
  v <- row("H30",k)
  stopifnot(all(v[4:6]==v[10:12]))
  a <- as.numeric(v[c(1,2)]); b <- as.numeric(v[c(7,8)])
  emit(tag("H30",k),all(a<b),v[3]!="_",v[9]!="_",a[2]-b[2],NA)
}

# P3. Two-sided normal approximation using the R distribution function.
stars <- function(z,levels=c(.05,.01,.001)) {
  p <- 2*pnorm(-z)
  rowSums(outer(p,levels,"<"))
}
r <- at("ratio")
tables <- sub("/[0-9]+/[0-9]+$","",r$key)
stopifnot(nrow(r)==377)
for(k in unique(tables)) {
  q <- r[tables==k,]
  original <- as.numeric(q$v1); z <- as.numeric(q$v2)
  lo <- as.numeric(q$v3); hi <- as.numeric(q$v4)
  stopifnot(all(lo<=z & z<=hi & lo>=0))
  emit(k,nrow(q),sum(original>0),sum(stars(z)!=original),
       sum(stars(z,c(.1,.05,.01))!=original),sum(stars(lo)>original | stars(hi)<original))
}
result_text <- paste(outputs,collapse="\n")
