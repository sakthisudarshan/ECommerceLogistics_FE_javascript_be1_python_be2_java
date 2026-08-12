ARG JAVA_VERSION=17
FROM eclipse-temurin:${JAVA_VERSION}-jdk AS build
WORKDIR /src
COPY src ./src
RUN javac --release ${JAVA_VERSION} -d out src/main/java/com/example/ecommercelogistics/resource/DomainResource.java
FROM eclipse-temurin:${JAVA_VERSION}-jre
WORKDIR /app
COPY --from=build /src/out ./out
EXPOSE 5002
CMD ["java","-cp","out","com.example.ecommercelogistics.resource.DomainResource"]
