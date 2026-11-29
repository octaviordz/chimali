package com.chimali.coverage

/** Marks an instrumentation class that requires a dedicated procedure outside routine coverage. */
@Target(AnnotationTarget.CLASS)
@Retention(AnnotationRetention.RUNTIME)
annotation class RoutineCoverageExcluded
