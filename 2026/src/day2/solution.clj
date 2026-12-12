(ns day2.solution
  (:require [clojure.java.io :as io]))

(def stations (vec "roygbv"))

(defn stations-seq [position]
  (let [get-pos #(nth stations (mod % (count stations)))]
    (lazy-seq
     (cons (get-pos position) (stations-seq (inc position))))))

(defn main []
  (with-open [rdr (io/reader (io/resource "day2/input.txt"))]
    (loop [steps 0 n (.read rdr)]
      (if (= n -1)
        steps
        (let [target (char n)
              result (take-while #(not= target %) (stations-seq (inc steps)))
              totalSteps (+ steps (count result) 1)]
          ; (println totalSteps newPosition) ; side-effect
          (recur totalSteps (.read rdr)))))))

(main)
