# SPDX-License-Identifier: Apache-2.0
# No packages, user profile, or network. Only the H15/H29 inputs arrive on stdin.
formatval(x::Missing) = "NA"
formatval(x::Bool) = string(Int(x))
formatval(x) = string(x)
emit(k,x...) = println(k, '\t', join(formatval.(x), "|"))
parts(x) = split(x, '\t')
number(x) = parse(Int,x)
avg(x) = sum(x)/length(x)
fraction(a,b) = iszero(b) ? missing : a/b

function contrast(v)
    @assert length(v)==4 && all(isfinite,v)
    a,b,c,d=v
    @assert b-a==d-c
    lo,hi=extrema([0,a,c,b+c])
    @assert hi-lo<=1000
    first=abs.([a,b])
    second=abs.([c,d])
    (avg(first)-avg(second), minimum(first)>maximum(second))
end

function gaps()
    lines=readlines(joinpath(@__DIR__,"..","trends","gaps.tsv"))
    @assert length(lines)==31
    seen=Dict{String,Vector{Int}}()
    labels=String[]
    for line in lines[2:end]
        x=parts(line)
        label=join(x[1:2],"/")
        key=label*"/"*x[3]
        @assert !haskey(seen,key)
        seen[key]=number.(x[end-3:end])
        push!(labels,label)
        emit("H28/"*key,contrast(seen[key])...)
    end
    for k in unique(labels)
        combined=(seen[k*"/M"]+seen[k*"/F"])/2
        emit("H28/"*k*"/equal",contrast(combined)...)
    end
    @assert contrast([90,40,55,5])==(35,false)
    @assert contrast([5,5,10,10])==(-5,false)
    @assert contrast(zeros(4))==(0,false)
    @assert count(v->contrast(v)[2],values(seen))==19
    @assert count(v->contrast(v)[1]>0,values(seen))==24
end

function restgroup(enough,barrier,a,b)
    @assert all(x->ismissing(x)||x in 1:5,(a,b))
    enough===true && return 1
    (enough!==false || barrier!==true || any(ismissing,(a,b))) && return missing
    4-count(x->x<=3,(a,b))
end
function rest(data)
    totals=zeros(Int,4)
    samples=[(3,3),(3,4),(4,4)]
    for x in data
        if x[1]=="capacity"
            enough=number(x[2])==0
            for (idx,n) in enumerate(number.(x[3:end]))
                group=restgroup(enough,!enough,samples[idx]...)
                totals[group]+=n
            end
        elseif x[1]=="risk"
            a,b=number.(x[2:end])
            emit("H29/gap",a-b)
        elseif x[1]=="strata"
            a,b,c,d,m=number.(x[3:end])
            emit("H29/"*x[2],a-m,d-m,d-a,c-a,d-b)
        end
    end
    @assert totals==[355,690,264,191]
    @assert restgroup(true,missing,missing,missing)==1
    @assert ismissing(restgroup(false,true,3,missing))
    emit("H29/groups",totals...,round.(Int,totals*1000/sum(totals))...)
end

function sites(data)
    records=filter(x->x[1]=="site",data)
    @assert sort([number(x[2]) for x in records])==collect(1:26)
    for scenario in ("raw","combined")
        places=[scenario=="combined" && x[3]=="center" ? "high" : x[3] for x in records]
        for place in unique(places)
            rows=records[places.==place]
            n=length(rows)
            known=[number(r[4]) for r in rows if r[4]!="NA"]
            t=[number(r[5]) for r in rows]
            blank=n-length(known)
            @assert all(>(0),known) && all(x->x in 0:6,t)
            size=blank>0 ? missing : avg(known)
            if scenario=="combined" && place=="park"
                @assert sum(known)==14 && blank==1
                size=15/n
            end
            emit("H15/"*scenario*"/"*place,n,sum(t),avg(t),count(>=(3),t),sum(known),blank,size)
        end
    end
end

function direction(b,good,bad)
    @assert isfinite(b) && good!=bad
    sign(b)*sign(bad-good)>0 ? "health_worse" : iszero(b) ? "unchanged" : "health_better"
end
function retirement()
    # H26 p.12 and Table 5, then the restricted worker-reference comparison.
    exercise,depression,subjective=.1457,.4622,.1525
    emit("H26/main",exercise,depression,subjective,
         exercise>0 ? "exercise_up" : "exercise_not_up",
         depression>0 ? "depression_up" : "depression_not_up",direction(subjective,1,5))
    @assert direction(subjective,5,1)==direction(-subjective,1,5)=="health_better"
    @assert direction(0,1,5)=="unchanged"
    retired,seeking=.3513,.9380
    emit("H26/restricted",retired,seeking,seeking-retired)
end

function care()
    # H27 p. 213. Father and mother, hours per week.
    before,after=[3,18],[6,23]
    @assert all(x->0<=x<=168,vcat(before,after)) && ismissing(fraction(1,0))
    change=after-before
    growth=fraction.(change,before)
    ratio=[fraction(m,f) for (f,m) in (before,after)]
    gap=[m-f for (f,m) in (before,after)]
    @assert ratio[1]>ratio[2] && gap[1]<gap[2] && growth[1]>growth[2]
    emit("H27/change",change...)
    emit("H27/growth",growth...)
    emit("H27/ratio",ratio...)
    emit("H27/gap",gap...)
end

function marriage()
    # H04 Table 2. Four continuous-marriage contrasts and the printed marks.
    estimates=[
        ("M/M",[1,1,1,1],nothing),
        ("M/N",[1.047,.925,1,.903],"0000"),
        ("M/MDM",[.931,.943,.908,.918],"0000"),
        ("M/MWM",[.893,.905,.904,.914],"0000"),
        ("M/MD",[1.269,1.102,1.172,1.054],"0000"),
        ("M/MW",[1.279,1.184,1.203,1.134],"2010"),
        ("M/repeat-",[1.471,1.292,1.297,1.180],"2000"),
        ("M/repeat+",[.929,.904,.861,.848],"0000"),
        ("F/M",[1,1,1,1],nothing),
        ("F/N",[1.259,1.051,1.105,.963],"0000"),
        ("F/MDM",[1.146,1.160,1.109,1.123],"0000"),
        ("F/MWM",[1.493,1.489,1.504,1.504],"2222"),
        ("F/MD",[1.236,1.026,1.098,.954],"0000"),
        ("F/MW",[1.273,1.110,1.224,1.103],"3030"),
        ("F/repeat-",[1.261,1.094,1.129,1.017],"2000"),
        ("F/repeat+",[1.479,1.504,1.384,1.411],"3322")]
    flag(c)=c=='0' ? "unmarked" : "marked"
    for (k,values,marks) in estimates
        @assert all(>(0),values)
        status=isnothing(marks) ? "reference" : flag(first(marks))*"_"*flag(last(marks))
        emit("H04/"*k,values...,status)
    end
    # Table 3. Paths have a different scale. Keep printed rounding residuals.
    for (k,a,b,c,flags) in [
        ("M/MW",.126,.358,.484,[0,1,1]),("M/repeat-",.166,.538,.703,[0,1,1]),
        ("F/MWM",.408,.019,.427,[1,0,1]),("F/MW",.098,.166,.264,[0,1,1]),
        ("F/repeat-",.017,.258,.275,[0,1,1]),("F/repeat+",.344,.232,.576,[1,1,1])]
        residual=round(c-(a+b),digits=6)
        @assert abs(residual)<=.0015
        emit("H04/paths/"*k,a,b,c,flags...,residual)
    end
end

println(stderr,"Julia ",VERSION)
println("key\tvalues")
data=parts.(readlines(stdin))
gaps()
rest(data)
sites(data)
retirement()
care()
marriage()
